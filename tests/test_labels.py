import csv
import random
import re

import pytest

from evals.make_labels import PICKS, RUNS, cited_ids, parse_report, write_form


def test_archived_sample_uses_all_failures_and_maximizes_distinct_questions():
    grades = {}
    for run in {run for run, _ in PICKS}:
        report = parse_report((RUNS / f"{run}.md").read_text())
        grades.update({(run, qid): item["prior"] for qid, item in report.items()})

    assert len(PICKS) == len(set(PICKS)) == 20
    failures = {key for key, passed in grades.items() if passed is False}
    assert len(failures) == 8 and failures <= set(PICKS)
    positives = [key for key in PICKS if grades[key] is True]
    assert len(positives) == 12
    assert {run for run, _ in positives} == {"akhir-tahap-2", "akhir-tahap-2-soal-baru"}
    assert len({qid for _, qid in PICKS}) == len({qid for _, qid in failures}) + 12


@pytest.mark.parametrize("grade, prior", [
    ("- [x] benar", True), ("- [ ] benar. **Gagal:** salah", False),
    ("- [ ] benar", None), ("Otomatis: **gagal**", None),
])
def test_report_preserves_answer_and_removes_diagnostics_and_repeat_suffix(grade, prior):
    answer = "**Jawaban aplikasi** (answered): \n\n- 2024-01: Ya. `pmk-168-2023/9`"
    report = (f"## contoh (ulangan 2)\n\n**Pertanyaan:** Apa?\n\n{answer}\n\n"
              f"**Jawaban rujukan:** Ya.\n\n**Pasal wajib yang hilang dari pencarian:** x\n\n{grade}\n")
    assert parse_report(report) == {"contoh": {"answer": answer, "reference": "Ya.", "prior": prior}}


def test_form_is_blind_mixed_and_reproducible(tmp_path):
    path = tmp_path / "labels.csv"
    write_form(path)
    with path.open(newline="") as file:
        reader = csv.DictReader(file)
        assert reader.fieldnames == ["id", "run", "period", "answer", "reference", "human_passed", "human_reason"]
        rows = list(reader)
    expected = PICKS.copy()
    random.Random(7).shuffle(expected)
    assert [(r["run"], r["id"]) for r in rows] == expected
    for row in rows:
        archived = (RUNS / f"{row['run']}.md").read_text()
        assert row["answer"] + "\n\n**Jawaban rujukan:** " + row["reference"] in archived
        assert row["period"] == ",".join(re.findall(r"^- (\d{4}-\d\d):", row["answer"], re.M))
        assert row["period"] and row["human_passed"] == row["human_reason"] == ""
    assert "Gagal:" not in path.read_text() and "[x]" not in path.read_text()
    original = path.read_bytes()
    with pytest.raises(FileExistsError):
        write_form(path)
    assert path.read_bytes() == original


def test_cited_ids_come_from_the_citation_at_the_end_of_each_answer_part():
    answer = ("**Jawaban aplikasi** (answered): `catatan`\n\n"
              "- 2024-07: Gunakan `TER`.\nLihat tabel. `pmk-168-2023/15, pp-58-2023/2`\n"
              "- 2023-07: Ya. `pmk-252-2008/10`\n"
              "- Belum terjawab: `pmk-168-2023/8`")
    assert cited_ids(answer) == ["pmk-168-2023/15", "pp-58-2023/2", "pmk-252-2008/10"]
