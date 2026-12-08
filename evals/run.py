"""Evaluate retrieval or complete answers and write a Markdown report for grading.

Run python -m evals.run --help for the supported options.
"""

import argparse
import math
import time
from datetime import date
from pathlib import Path
from tempfile import NamedTemporaryFile

import yaml

from pph21.answer import Answer, Search, answer
from pph21.azure import AzureModel, search_index
from pph21.retrieval import Retriever, context_search

from .check_judge import cited_texts, require_calibrated
from .judge import JUDGE_MODEL, judge_answer, live_judge
from .score import missing_clauses, passed

_HERE = Path(__file__).parent
# gpt-5.4-mini Data Zone Standard, USD per token, 4 December 2026.
_INPUT_PRICE, _OUTPUT_PRICE = 0.90e-6, 5.40e-6
_AVAILABLE_OPTIONS = frozenset({"rewrite", "ayat", "rerank"})


def load_questions(names: list[str], holdout: bool) -> list[dict]:
    paths = [_HERE / name for name in names]
    holdout_path = _HERE / "holdout_questions.yaml"
    has_holdout = any(
        path.name == holdout_path.name or path.resolve().name == holdout_path.name
        or (holdout_path.exists() and path.exists() and path.samefile(holdout_path))
        for path in paths
    )
    if has_holdout != holdout:
        raise SystemExit("Gunakan --holdout bersama holdout_questions.yaml.")
    return [question for path in paths for question in yaml.safe_load(path.read_text(encoding="utf-8"))]


def retrieval_texts(question: str, model: AzureModel, options: frozenset[str], today: date) -> list[str]:
    if "rewrite" in options:
        return [question, *model.parse(question, today).search_queries[:3]]
    return [question]


def _cost(model: AzureModel) -> float:
    return model.input_tokens * _INPUT_PRICE + model.output_tokens * _OUTPUT_PRICE


def _run(question: dict, model: AzureModel, find: Search, *, rep: int, options: frozenset[str],
         retrieval_only: bool, arm: str = "rag") -> dict:
    today = date.today()
    search_start = time.perf_counter()
    search_before = _cost(model)
    hits = {}
    search_error = None
    if question["clauses"]:
        try:
            texts = retrieval_texts(question["question"], model, options, today)
            for period in question["clauses"]:
                hits[period] = [clause.id for clause in find(texts, date.fromisoformat(f"{period}-01"))]
        except Exception as error:  # Count the question as a miss, then continue with the next one.
            search_error = f"GALAT {type(error).__name__}: {error}"
    search_seconds = time.perf_counter() - search_start
    search_cost = _cost(model) - search_before

    reply = verdict = None
    seconds = cost = 0.0
    if not retrieval_only:
        before = _cost(model)
        start = time.perf_counter()
        try:
            reply = answer(question["question"], model, find, today)
            verdict = passed(question, reply)
        except Exception as error:  # Record a failed answer, then continue with the next question.
            reply = Answer(status="not_found", message=f"GALAT {type(error).__name__}: {error}")
            verdict = False
        seconds = time.perf_counter() - start
        cost = _cost(model) - before
    return {
        "question": question, "rep": rep, "answer": reply, "passed": verdict, "judge_reason": None,
        "search_error": search_error,
        "hits": hits, "missing": missing_clauses(question, hits) if arm == "rag" else [],
        "seconds": seconds, "search_seconds": search_seconds, "cost": cost, "search_cost": search_cost,
    }


def _score(results: list[dict]) -> str:
    return f"{sum(result['passed'] is True for result in results)} dari {len(results)}"


def _summary(results: list[dict], arm: str, retrieval_only: bool = False) -> list[str]:
    retrieval = [result for result in results if result["question"]["clauses"]]
    recall = "tidak berlaku"
    if arm == "rag" and retrieval:
        found = sum(not result["missing"] for result in retrieval)
        recall = f"{found} dari {len(retrieval)} ({found / len(retrieval):.0%})"
    rows = [
        "| Ukuran | Hasil | Target |",
        "|---|---|---|",
        f"| Semua pasal wajib ada di lima hasil pertama | {recall} | {'≥ 90%' if arm == 'rag' else '—'} |",
    ]
    if retrieval_only:
        seconds = sorted(result["search_seconds"] for result in retrieval)
        costs = [result["search_cost"] for result in retrieval]
        label = "pencarian"
    else:
        amounts = [result for result in results if "amounts" in result["question"]]
        unanswerable = [result for result in results if result["question"]["kind"] in {"clarify", "out_of_scope"}]
        manual = sum(result["passed"] is None for result in retrieval)
        if amounts:
            rows.append(f"| Hitungan benar sampai rupiah | {_score(amounts)} | 100% |")
        if unanswerable:
            rows.append(f"| Bertanya balik atau mengaku tidak tahu | {_score(unanswerable)} | 100% |")
        rows.append(f"| Jawaban benar dan didukung kutipan | {_score(retrieval)} lulus, {manual} perlu dinilai | ≥ 90% |")
        seconds = sorted(result["seconds"] for result in results)
        costs = [result["cost"] for result in results]
        label = "jawaban"
    rows += [
        f"| Biaya {label} rata-rata per pertanyaan | ${sum(costs) / len(costs):.6f} | Dicatat |",
        f"| Latensi {label} p95 | {seconds[math.ceil(0.95 * len(seconds)) - 1]:.1f} detik | Dicatat |",
    ]
    errors = sum(bool(result.get(key)) for result in results for key in ("search_error", "judge_error"))
    if errors:
        rows.append(f"| Galat pencarian atau judge | {errors} | 0 |")
    judge_costs = [result["judge_cost"] for result in results if "judge_cost" in result]
    if judge_costs:
        total = sum(judge_costs)
        rows.append(f"| Biaya judge ({len(judge_costs)} penilaian) | ${total:.6f} total, "
                    f"${total / len(results):.6f} per pertanyaan | Dicatat |")
    return rows


def answer_lines(reply: Answer) -> list[str]:
    return [
        f"**Jawaban aplikasi** ({reply.status}): {reply.message}", "",
        *[f"- {part.period}: {part.text} `{', '.join(part.clauses)}`" for part in reply.parts],
        *[f"- Belum terjawab: {message}" for message in reply.unanswered],
    ]


def _details(result: dict) -> list[str]:
    question, reply = result["question"], result["answer"]
    lines = [f"## {question['id']} (ulangan {result['rep']})", "", f"**Pertanyaan:** {question['question']}", ""]
    if reply is not None:
        lines += [*answer_lines(reply), "", f"**Jawaban rujukan:** {question['answer']}", ""]
    if reply is None or result["missing"]:
        lines += ["**Hasil pencarian per masa pajak:**", ""]
        lines += [f"- {period}: {', '.join(ids) or 'tidak ada hasil'}" for period, ids in result["hits"].items()]
        lines.append("")
    if result.get("search_error"):
        lines += [f"**Pencarian gagal:** {result['search_error']}", ""]
    if result["missing"]:
        lines += [f"**Pasal wajib yang hilang dari pencarian:** {', '.join(result['missing'])}.", ""]
    if reply is not None:
        grades = {True: "Otomatis: lulus", False: "Otomatis: **gagal**", None: "- [ ] benar dan didukung kutipan"}
        if result.get("judge_error"):
            lines += [f"Judge gagal: {result['judge_error']}", ""]
        if result["judge_reason"] is not None:
            grade = "lulus" if result["passed"] else "**gagal**"
            lines += [f"Judge: {grade}. {result['judge_reason']}", ""]
        else:
            lines += [grades[result["passed"]], ""]
    return lines


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("name")
    parser.add_argument("--no-date-filter", action="store_true")
    parser.add_argument("--questions", nargs="+", default=["questions.yaml"])
    parser.add_argument("--retrieval", default="raw", help="raw atau kombinasi rewrite,ayat,rerank")
    parser.add_argument("--arm", choices=["rag", "context"], default="rag")
    parser.add_argument("--reps", type=int, default=1)
    parser.add_argument("--retrieval-only", action="store_true")
    parser.add_argument("--judge", action="store_true")
    parser.add_argument("--holdout", action="store_true")
    args = parser.parse_args()
    if args.judge and args.retrieval_only:
        parser.error("--judge memerlukan evaluasi jawaban lengkap.")
    if args.reps < 1:
        parser.error("--reps harus minimal 1.")
    if not args.name or Path(args.name).name != args.name:
        parser.error("Gunakan nama laporan tanpa direktori.")
    options = frozenset() if args.retrieval == "raw" else frozenset(s.strip() for s in args.retrieval.split(","))
    if unknown := options - _AVAILABLE_OPTIONS:
        parser.error(f"Opsi retrieval tidak dikenal: {', '.join(sorted(unknown))}.")
    if args.arm == "context" and options:
        parser.error("Opsi retrieval hanya berlaku untuk --arm rag.")

    name = f"uji-{args.name}" if args.holdout else args.name
    path = _HERE / "runs" / f"{name}.md"
    path.parent.mkdir(exist_ok=True)
    if path.exists(follow_symlinks=False):
        raise FileExistsError(f"Laporan sudah ada: {path}")

    judge = None
    if args.judge:
        require_calibrated()
        judge = live_judge()
        if judge is None:
            parser.error("Atur OPENROUTER_API_KEY untuk menggunakan judge.")
    questions = load_questions(args.questions, args.holdout)
    if args.retrieval_only:
        questions = [question for question in questions if question["clauses"]]
    if not questions:
        parser.error("Tidak ada soal untuk mode evaluasi ini.")

    model = AzureModel(rewrite="rewrite" in options)
    search = (context_search if args.arm == "context"
              else Retriever(search_index, options, model.rerank if "rerank" in options else None))

    def find(texts, period):
        return search(texts, None if args.no_date_filter else period)

    header = [
        f"# Evaluasi: {name}", "", date.today().isoformat(), "",
        f"- arm: {args.arm}", f"- retrieval: {args.retrieval}", f"- reps: {args.reps}",
        f"- berkas soal: {', '.join(args.questions)} ({len(questions)} soal)",
        f"- filter masa pajak: {'nonaktif' if args.no_date_filter else 'aktif'}",
        f"- mode: {'pencarian saja' if args.retrieval_only else 'jawaban lengkap'}",
        "- Biaya mencakup token model. Biaya embedding tidak dihitung.", "",
    ]
    results = [_run(question, model, find, rep=rep, options=options, retrieval_only=args.retrieval_only,
                    arm=args.arm) for question in questions for rep in range(1, args.reps + 1)]
    if judge is not None:
        header.insert(-1, f"- Judge: {JUDGE_MODEL}")
        for result in results:
            if result["passed"] is None:
                question = result["question"]
                response = "\n".join(answer_lines(result["answer"]))
                cited = cited_texts(clause_id for part in result["answer"].parts for clause_id in part.clauses)
                try:
                    verdict = judge_answer(judge, question["question"], question["answer"], response, cited)
                except Exception as error:  # Keep the paid answers. The answer stays for manual grading.
                    result["judge_error"] = f"GALAT {type(error).__name__}: {error}"
                    continue
                result.update(passed=verdict.passed, judge_reason=verdict.reason, judge_cost=verdict.cost)
    summary = _summary(results, args.arm, args.retrieval_only)
    details = [line for result in results for line in _details(result)]
    # A hard link publishes the complete file only if this report name is still free.
    with NamedTemporaryFile("x", encoding="utf-8", dir=path.parent) as report:
        report.write("\n".join([*header, *summary, "", *details]))
        report.flush()
        path.hardlink_to(report.name)
    print("\n".join(summary))
    for result in results:
        if result["passed"] is False or result["missing"]:
            reply = result["answer"]
            print(result["question"]["id"], f"(ulangan {result['rep']})", "| hilang:", result["missing"],
                  "|", reply.message if reply is not None else "")


if __name__ == "__main__":
    main()
