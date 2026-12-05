"""Run the evaluation set against Azure and write a report for manual grading.

uv run --env-file .env python -m evals.run NAMA [--no-date-filter] [--questions BERKAS]
"""

import argparse
import math
import time
from datetime import date
from pathlib import Path

import yaml

from pph21.answer import Answer, answer
from pph21.azure import AzureModel, search

from .score import missing_clauses, passed

_HERE = Path(__file__).parent
# gpt-5.4-mini Data Zone Standard, USD per token, 4 December 2026. Embeddings are negligible.
_INPUT_PRICE, _OUTPUT_PRICE = 0.90e-6, 5.40e-6


def _run(question: dict, model: AzureModel, find) -> dict:
    hits = {
        period: [clause.id for clause in find(question["question"], date.fromisoformat(f"{period}-01"))]
        for period in question["clauses"]
    }
    before = (model.input_tokens, model.output_tokens)
    start = time.perf_counter()
    try:
        result = answer(question["question"], model, find, date.today())
        verdict = passed(question, result)
    except Exception as error:  # One failed question must not stop the others.
        result = Answer(status="not_found", message=f"GALAT {type(error).__name__}: {error}")
        verdict = False
    return {
        "question": question,
        "answer": result,
        "passed": verdict,
        "hits": hits,
        "missing": missing_clauses(question, hits),
        "seconds": time.perf_counter() - start,
        "cost": (model.input_tokens - before[0]) * _INPUT_PRICE + (model.output_tokens - before[1]) * _OUTPUT_PRICE,
    }


def _score(results: list[dict]) -> str:
    return f"{sum(result['passed'] is True for result in results)} dari {len(results)}"


def _summary(results: list[dict]) -> list[str]:
    retrieval = [result for result in results if result["question"]["clauses"]]
    found = sum(not result["missing"] for result in retrieval)
    amounts = [result for result in results if "amounts" in result["question"]]
    unanswerable = [result for result in results if result["question"]["kind"] in {"clarify", "out_of_scope"}]
    manual = sum(result["passed"] is None for result in retrieval)
    seconds = sorted(result["seconds"] for result in results)
    return [
        "| Ukuran | Hasil | Target |",
        "|---|---|---|",
        f"| Semua pasal wajib ada di lima hasil pertama | {found} dari {len(retrieval)} ({found / len(retrieval):.0%}) | ≥ 90% |",
        f"| Hitungan benar sampai rupiah | {_score(amounts)} | 100% |",
        f"| Bertanya balik atau mengaku tidak tahu | {_score(unanswerable)} | 100% |",
        f"| Jawaban benar dan didukung kutipan | {manual} dari {len(retrieval)} perlu dinilai, sisanya gagal | ≥ 90% |",
        f"| Biaya rata-rata per pertanyaan | ${sum(result['cost'] for result in results) / len(results):.4f} | Dicatat |",
        f"| Latensi p95 | {seconds[math.ceil(0.95 * len(seconds)) - 1]:.1f} detik | Dicatat |",
    ]


def _details(result: dict) -> list[str]:
    question, reply = result["question"], result["answer"]
    lines = [f"## {question['id']}", "", f"**Pertanyaan:** {question['question']}", "", f"**Jawaban aplikasi** ({reply.status}): {reply.message}", ""]
    lines += [f"- {part.period}: {part.text} `{', '.join(part.clauses)}`" for part in reply.parts]
    lines += [f"- Belum terjawab: {message}" for message in reply.unanswered]
    lines += ["", f"**Jawaban rujukan:** {question['answer']}", ""]
    if result["missing"]:
        lines += [f"**Pasal wajib yang hilang dari pencarian:** {', '.join(result['missing'])}. Hasil pencarian: {result['hits']}", ""]
    lines += [{True: "Otomatis: lulus", False: "Otomatis: **gagal**", None: "- [ ] benar dan didukung kutipan"}[result["passed"]], ""]
    return lines


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("name")
    parser.add_argument("--no-date-filter", action="store_true")
    parser.add_argument("--questions", default="questions.yaml")
    args = parser.parse_args()

    def find(text, period):
        return search(text, None if args.no_date_filter else period)

    path = _HERE / "runs" / f"{args.name}.md"
    path.parent.mkdir(exist_ok=True)
    # Refuse to overwrite a report that may already hold manual grades.
    with path.open("x", encoding="utf-8") as report:
        questions = yaml.safe_load((_HERE / args.questions).read_text(encoding="utf-8"))
        model = AzureModel()
        results = [_run(question, model, find) for question in questions]
        summary = _summary(results)
        details = [line for result in results for line in _details(result)]
        report.write("\n".join([f"# Evaluasi: {args.name}", "", f"{date.today().isoformat()}", "", *summary, "", *details]))
    print("\n".join(summary))
    for result in results:
        if result["passed"] is False or result["missing"]:
            print(result["question"]["id"], result["answer"].status, "| hilang:", result["missing"], "|", result["answer"].message)


if __name__ == "__main__":
    main()
