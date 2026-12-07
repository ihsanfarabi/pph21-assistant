"""Periksa hasil judge terhadap 20 label manusia sebelum menilai jawaban lain."""

import argparse
import csv
import hashlib
import json
import re
from collections.abc import Iterable
from functools import cache
from pathlib import Path

import yaml

from pph21.clauses import load_clauses

from . import judge
from .judge import Verdict, judge_answer, live_judge
from .make_labels import FIELDS, PICKS, cited_ids, form_rows

HERE = Path(__file__).parent
RUNS = HERE / "runs"
LABELS = HERE / "labels.csv"


@cache
def _articles() -> dict[str, str]:
    return {clause.id: clause.text for clause in load_clauses()}


def cited_texts(clause_ids: Iterable[str]) -> dict[str, str]:
    articles = _articles()
    return {clause_id: articles[clause_id] for clause_id in clause_ids}


def agreement(rows: list[dict], verdicts: list[Verdict]) -> int:
    return sum((row["human_passed"] == "ya") == verdict.passed
               for row, verdict in zip(rows, verdicts, strict=True))


def _calibration_data() -> tuple[list[dict], list[dict]]:
    if not LABELS.is_file():
        raise SystemExit("Buat dan isi evals/labels.csv sebelum kalibrasi.")
    with LABELS.open(encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames != list(FIELDS):
            raise SystemExit("Kolom evals/labels.csv berbeda dari formulir asli.")
        rows = list(reader)

    by_id = {(row["run"], row["id"]): row for row in rows}
    if len(rows) != 20 or len(by_id) != 20 or set(by_id) != set(PICKS):
        raise SystemExit("Kalibrasi memerlukan tepat 20 pasangan run dan id dari formulir asli.")

    questions = {}
    for name in ("questions.yaml", "new_questions.yaml"):
        for q in yaml.safe_load((HERE / name).read_text(encoding="utf-8")):
            if q["id"] in questions:
                raise SystemExit(f"ID soal pengembangan ganda: {q['id']}.")
            questions[q["id"]] = q["question"]

    ordered = []
    materials = []
    for original in form_rows():
        row = by_id[original["run"], original["id"]]
        if (None in row or None in row.values()
                or any(row[key] != original[key] for key in ("period", "answer", "reference"))):
            raise SystemExit(f"Isi formulir berbeda dari laporan {row['run']}, soal {row['id']}.")
        if row["human_passed"] not in {"ya", "tidak"}:
            raise SystemExit("Isi human_passed dengan ya atau tidak untuk semua 20 jawaban.")
        if not row["human_reason"].strip():
            raise SystemExit("Isi human_reason untuk semua 20 jawaban.")
        ordered.append(row)
        materials.append({
            "question": questions[row["id"]], "reference": row["reference"], "answer": row["answer"],
            "cited": cited_texts(cited_ids(row["answer"])),
        })
    return ordered, materials


def _report_header(rows: list[dict], materials: list[dict]) -> list[str]:
    prompt_hash = hashlib.sha256(judge.INSTRUCTIONS.encode()).hexdigest()[:8]
    inputs = json.dumps([judge.INSTRUCTIONS, judge.JUDGE_MODEL, rows, materials],
                        ensure_ascii=False, sort_keys=True)
    fingerprint = hashlib.sha256(inputs.encode()).hexdigest()
    return ["# Kalibrasi judge", "", f"Model: {judge.JUDGE_MODEL}", f"Rubrik: {prompt_hash}",
            f"SHA-256 masukan kalibrasi: {fingerprint}", "Sampel: 20 jawaban, 1 ulangan per jawaban.", ""]


def _row_prefix(row: dict, passed: bool) -> str:
    label = "ya" if passed else "tidak"
    status = "ok" if label == row["human_passed"] else "FAIL"
    return f"- {status} `{row['run']}/{row['id']}` (manusia {row['human_passed']}, judge {label}): "


def calibrate(name: str) -> bool:
    if not name or Path(name).name != name:
        raise SystemExit("Gunakan nama laporan tanpa direktori.")
    path = RUNS / f"judge-{name}.md"
    if path.exists(follow_symlinks=False):
        raise FileExistsError(f"Laporan sudah ada: {path}")
    rows, materials = _calibration_data()
    client = live_judge()
    if client is None:
        raise SystemExit("Tetapkan OPENROUTER_API_KEY sebelum menjalankan kalibrasi.")
    lines = _report_header(rows, materials)
    with path.open("x", encoding="utf-8") as file:
        try:
            verdicts = [judge_answer(client, **material, model=judge.JUDGE_MODEL) for material in materials]
            for row, verdict in zip(rows, verdicts, strict=True):
                lines.append(_row_prefix(row, verdict.passed) + " ".join(verdict.reason.split()))
            count = agreement(rows, verdicts)
            summary = f"{count} dari 20 cocok"
            cost = sum(verdict.cost for verdict in verdicts)
            file.write("\n".join([*lines, "", f"Biaya judge total: ${cost:.8f}", summary, ""]))
            file.flush()
        except BaseException:
            path.unlink()
            raise
    print(summary)
    return count >= 18


def require_calibrated() -> None:
    """Periksa versi rubrik, model, label, dan 20 putusan pada laporan kalibrasi."""
    rows, materials = _calibration_data()
    header = _report_header(rows, materials)
    for path in RUNS.glob("judge-*.md"):
        lines = path.read_text(encoding="utf-8").splitlines()
        if lines[:len(header)] != header or len(lines) != len(header) + 23:
            continue
        count = 0
        for row, line in zip(rows, lines[len(header):-3], strict=True):
            human_passed = row["human_passed"] == "ya"
            if line.startswith(_row_prefix(row, human_passed)):
                count += 1
            elif not line.startswith(_row_prefix(row, not human_passed)):
                break
        else:
            if (count >= 18 and lines[-3] == "" and lines[-1] == f"{count} dari 20 cocok"
                    and re.fullmatch(r"Biaya judge total: \$[0-9]+\.[0-9]{8}", lines[-2])):
                return
    raise SystemExit("Judge memerlukan laporan kalibrasi yang cocok dengan rubrik, model, dan label "
                     "saat ini serta minimal 18 dari 20 putusan yang cocok.")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name")
    args = parser.parse_args()
    raise SystemExit(0 if calibrate(args.name) else 1)


if __name__ == "__main__":
    main()
