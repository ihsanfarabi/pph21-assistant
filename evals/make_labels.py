"""Buat formulir penilaian manusia dari laporan pengembangan yang telah dinilai."""

import csv
import random
import re
from pathlib import Path

RUNS = Path(__file__).resolve().parent / "runs"
FIELDS = ("id", "run", "period", "answer", "reference", "human_passed", "human_reason")
PICKS: list[tuple[str, str]] = [
    ("akhir-tahap-2", "aturan-05"),
    ("akhir-tahap-2-soal-baru", "baru-09"),
    ("akhir-tahap-2-soal-baru", "baru-10"),
    ("soal-baru-1", "baru-02"),
    ("soal-baru-2", "baru-02"),
    ("soal-baru-2", "baru-09"),
    ("soal-baru-3", "baru-02"),
    ("soal-baru-3", "baru-09"),
    ("akhir-tahap-2", "aturan-01"),
    ("akhir-tahap-2", "aturan-02"),
    ("akhir-tahap-2", "aturan-03"),
    ("akhir-tahap-2", "aturan-08"),
    ("akhir-tahap-2", "banding-02"),
    ("akhir-tahap-2", "banding-04"),
    ("akhir-tahap-2-soal-baru", "baru-01"),
    ("akhir-tahap-2-soal-baru", "baru-03"),
    ("akhir-tahap-2-soal-baru", "baru-05"),
    ("akhir-tahap-2-soal-baru", "baru-06"),
    ("akhir-tahap-2-soal-baru", "baru-07"),
    ("akhir-tahap-2-soal-baru", "baru-08"),
]


def parse_report(text: str) -> dict[str, dict]:
    questions = {}
    sections = re.split(r"^## (\S+)(?: \(ulangan \d+\))? *$", text, flags=re.MULTILINE)
    for qid, section in zip(sections[1::2], sections[2::2], strict=True):
        start = re.search(r"^\*\*Jawaban aplikasi\*\* ", section, flags=re.MULTILINE)
        if start is None:  # Laporan khusus pencarian tidak memuat jawaban.
            continue
        answer, reference_block = section[start.start():].split("\n\n**Jawaban rujukan:** ", 1)
        reference, _, footer = reference_block.partition("\n\n")
        prior = None
        if re.search(r"^- \[x\]", footer, re.MULTILINE):
            prior = True
        elif re.search(r"^- \[ \].*\*\*Gagal:\*\*", footer, re.MULTILINE):
            prior = False
        questions[qid] = {"answer": answer, "reference": reference.rstrip("\n"), "prior": prior}
    return questions


def cited_ids(answer: str) -> list[str]:
    ids = []
    parts = re.split(r"(?=^- (?:\d{4}-\d{2}|Belum terjawab): )", answer, flags=re.MULTILINE)
    for part in parts[1:]:
        if part.startswith("- Belum terjawab: "):
            continue
        if citation := re.search(r" `([^`\n]*)`\s*\Z", part):
            ids.extend(value.strip() for value in citation[1].split(",") if value.strip())
    return ids


def form_rows() -> list[dict[str, str]]:
    reports = {run: parse_report((RUNS / f"{run}.md").read_text(encoding="utf-8"))
               for run in {run for run, _ in PICKS}}
    rows = []
    for run, qid in PICKS:
        item = reports[run][qid]
        periods = re.findall(r"^- (\d{4}-\d{2}):", item["answer"], flags=re.MULTILINE)
        rows.append({
            "id": qid, "run": run, "period": ",".join(periods),
            "answer": item["answer"], "reference": item["reference"],
            "human_passed": "", "human_reason": "",
        })
    random.Random(7).shuffle(rows)
    return rows


def write_form(path: Path) -> None:
    rows = form_rows()
    with path.open("x", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    write_form(RUNS.parent / "labels.csv")
