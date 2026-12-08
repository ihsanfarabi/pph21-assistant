import sys
from datetime import date
from types import SimpleNamespace

import pytest
import yaml

from evals import run
from evals.run import _summary, answer_lines, load_questions, retrieval_texts
from pph21.answer import Answer, Part

PERIOD = date(2024, 1, 1)
ARTICLE = "pmk-168-2023/8"
RULE = {
    "id": "aturan-test", "kind": "rule", "question": "Aturannya?", "answer": "Menurut pasal.",
    "clauses": {"2024-01": [ARTICLE]},
}
CLARIFY = {"id": "tanya-test", "kind": "clarify", "question": "Berapa?", "answer": "Bulan apa?", "clauses": {}}


def test_holdout_needs_the_flag():
    with pytest.raises(SystemExit):
        load_questions(["./holdout_questions.yaml"], holdout=False)
    with pytest.raises(SystemExit):
        load_questions(["questions.yaml"], holdout=True)
    assert len(load_questions(["questions.yaml", "new_questions.yaml"], holdout=False)) == 40


def test_retrieval_texts_parses_only_for_rewrite():
    assert retrieval_texts("Q", object(), frozenset(), PERIOD) == ["Q"]

    def parse(text, today):
        assert (text, today) == ("Q", PERIOD)
        return SimpleNamespace(search_queries=["q1", "q2", "q3", "q4"])

    assert retrieval_texts("Q", SimpleNamespace(parse=parse), frozenset({"rewrite"}), PERIOD) == ["Q", "q1", "q2", "q3"]


def test_answer_lines_preserves_the_manual_grading_block():
    reply = Answer(status="answered", message="Pesan", unanswered=["Bagian B"],
                   parts=[Part(period="2024-01", text="Bagian A", clauses=[ARTICLE])])
    assert answer_lines(reply) == [
        "**Jawaban aplikasi** (answered): Pesan", "",
        f"- 2024-01: Bagian A `{ARTICLE}`", "- Belum terjawab: Bagian B",
    ]


def fake_result(passed, missing):
    return dict(question=RULE, rep=1, answer=Answer(status="answered"), passed=passed, judge_reason=None,
                hits={}, missing=missing, seconds=4.0, search_seconds=2.0, cost=0.02, search_cost=0.01)


def test_summary_counts_every_repetition_and_hides_recall_for_context():
    results = [fake_result(True, []), fake_result(None, [ARTICLE])] * 3
    rag = "\n".join(_summary(results, arm="rag"))
    assert "3 dari 6 (50%)" in rag
    assert "lima hasil pertama | tidak berlaku" in "\n".join(_summary(results, arm="context"))


def test_retrieval_summary_uses_search_cost_and_nearest_rank_p95():
    results = [fake_result(None, []) for _ in range(20)]
    for n, result in enumerate(results, 1):
        result["search_seconds"] = n
    rows = _summary(results, arm="rag", retrieval_only=True)
    assert len(rows) == 5
    assert any("19.0 detik" in row for row in rows)
    assert any("$0.010000" in row for row in rows)


def call_cli(monkeypatch, *args):
    monkeypatch.setattr(sys, "argv", ["evals.run", *args])
    run.main()


@pytest.fixture
def datasets(tmp_path, monkeypatch):
    monkeypatch.setattr(run, "_HERE", tmp_path)
    (tmp_path / "rules.yaml").write_text(yaml.safe_dump([RULE]))
    (tmp_path / "clarify.yaml").write_text(yaml.safe_dump([CLARIFY]))
    return tmp_path / "runs"


@pytest.mark.parametrize("no_date_filter", [False, True])
def test_full_cli_counts_reps_and_applies_filter_to_both_searches(datasets, monkeypatch, no_date_filter):
    calls = []

    def search(text, period, index, top):
        calls.append((text, period, index, top))
        return [ARTICLE]

    def answer(question, model, find, today):
        if question == RULE["question"]:
            find([question], PERIOD)
            return Answer(status="answered", message="Pesan")
        return Answer(status="clarify")

    monkeypatch.setattr(run, "search_index", search)
    monkeypatch.setattr(run, "answer", answer)
    args = ["full", "--questions", "rules.yaml", "clarify.yaml", "--reps", "2"]
    if no_date_filter:
        args.append("--no-date-filter")
    call_cli(monkeypatch, *args)
    assert calls == [(RULE["question"], None if no_date_filter else PERIOD, "pasal", 5)] * 4
    report = (datasets / "full.md").read_text()
    assert "2 dari 2 (100%)" in report and "rules.yaml" in report and "clarify.yaml" in report
    assert "rag" in report and "raw" in report
    for question in (RULE, CLARIFY):
        for rep in (1, 2):
            assert f"## {question['id']} (ulangan {rep})" in report
    with pytest.raises(FileExistsError):
        call_cli(monkeypatch, *args)
    assert len(calls) == 4 and (datasets / "full.md").read_text() == report


def test_retrieval_only_reports_rankings_without_grading_answers(datasets, monkeypatch):
    monkeypatch.setattr(run, "search_index", lambda *args: [ARTICLE])
    monkeypatch.setattr(run, "answer", lambda *args: pytest.fail("retrieval-only called answer"))
    call_cli(monkeypatch, "cari", "--questions", "rules.yaml", "clarify.yaml", "--retrieval-only", "--reps", "2")
    report = (datasets / "cari.md").read_text()
    assert "2 dari 2 (100%)" in report and ARTICLE in report and "p95" in report
    assert report.count("## aturan-test") == 2 and "## tanya-test" not in report
    assert "Jawaban aplikasi" not in report and "didukung kutipan" not in report
    assert "embedding" in report.lower()


def test_context_details_do_not_grade_the_first_five(datasets, monkeypatch):
    def context(texts, period):
        assert period is None
        return [SimpleNamespace(id=f"other-{i}") for i in range(5)] + [SimpleNamespace(id=ARTICLE)]

    monkeypatch.setattr(run, "context_search", context)
    monkeypatch.setattr(run, "answer", lambda *args: Answer(status="answered"))
    call_cli(monkeypatch, "konteks", "--questions", "rules.yaml", "--arm", "context", "--no-date-filter")
    report = (datasets / "konteks.md").read_text()
    assert "lima hasil pertama | tidak berlaku" in report
    assert "Pasal wajib yang hilang" not in report


@pytest.mark.parametrize("flags", [
    ["--judge", "--retrieval-only"], ["--reps", "0"], ["--retrieval", "unknown"],
])
def test_unsupported_runs_exit_before_creating_a_report(datasets, monkeypatch, flags):
    with pytest.raises(SystemExit):
        call_cli(monkeypatch, "invalid", "--questions", "rules.yaml", *flags)
    assert not (datasets / "invalid.md").exists()


def test_holdout_prefix_uses_a_synthetic_fixture(datasets, monkeypatch):
    (datasets.parent / "holdout_questions.yaml").write_text(yaml.safe_dump([RULE]))
    monkeypatch.setattr(run, "search_index", lambda *args: [])
    call_cli(monkeypatch, "tes", "--questions", "holdout_questions.yaml", "--holdout", "--retrieval-only")
    report = (datasets / "uji-tes.md").read_text()
    assert "0 dari 1 (0%)" in report and ARTICLE in report


def test_search_and_answer_costs_use_separate_token_deltas(monkeypatch):
    model = SimpleNamespace(input_tokens=123, output_tokens=45)

    def search(texts, period):
        model.input_tokens += 1000
        return []

    def answer(*args):
        model.output_tokens += 2000
        return Answer(status="answered")

    monkeypatch.setattr(run, "answer", answer)
    result = run._run(RULE, model, search, rep=2, options=frozenset(), retrieval_only=False)
    assert result["cost"] == pytest.approx(2000 * run._OUTPUT_PRICE)
    assert result["search_cost"] == pytest.approx(1000 * run._INPUT_PRICE)
    assert result["rep"] == 2 and result["judge_reason"] is None


def test_holdout_name_requires_the_flag_even_if_the_file_is_missing(tmp_path, monkeypatch):
    monkeypatch.setattr(run, "_HERE", tmp_path)
    with pytest.raises(SystemExit, match="--holdout"):
        load_questions(["holdout_questions.yaml"], holdout=False)


@pytest.mark.parametrize("alias_name", ["HOLDOUT_QUESTIONS.YAML", "other.yaml"])
def test_holdout_guard_recognizes_file_identity(tmp_path, monkeypatch, alias_name):
    monkeypatch.setattr(run, "_HERE", tmp_path)
    source = tmp_path / "holdout_questions.yaml"
    source.write_text(yaml.safe_dump([RULE]))
    alias = tmp_path / alias_name
    if not alias.exists():
        alias.hardlink_to(source)
    with pytest.raises(SystemExit, match="--holdout"):
        load_questions([alias_name], holdout=False)
    assert load_questions([alias_name], holdout=True) == [RULE]


def test_failed_retrieval_is_recorded_and_later_questions_still_run(datasets, monkeypatch):
    calls = []

    def flaky(*args):
        calls.append(args)
        if len(calls) == 1:
            raise ConnectionError("offline")
        return [ARTICLE]

    monkeypatch.setattr(run, "search_index", flaky)
    call_cli(monkeypatch, "flaky", "--questions", "rules.yaml", "--retrieval-only", "--reps", "2")
    report = (datasets / "flaky.md").read_text()
    assert len(calls) == 2
    assert "1 dari 2 (50%)" in report
    assert "**Pencarian gagal:** GALAT ConnectionError: offline" in report
    assert "| Galat pencarian atau judge | 1 | 0 |" in report


def test_rule_only_runs_omit_empty_calculation_and_clarify_rows(datasets, monkeypatch):
    monkeypatch.setattr(run, "search_index", lambda *args: [ARTICLE])
    monkeypatch.setattr(run, "answer", lambda *args: Answer(status="answered"))
    call_cli(monkeypatch, "aturan", "--questions", "rules.yaml")
    report = (datasets / "aturan.md").read_text()
    assert "Hitungan benar" not in report and "Bertanya balik" not in report
    assert "Galat" not in report


def test_another_run_can_publish_first_without_losing_its_report(datasets, monkeypatch):
    path = datasets / "race.md"

    def search(*args):
        with path.open("x") as other:
            other.write("Manually graded")
        return [ARTICLE]

    monkeypatch.setattr(run, "search_index", search)
    with pytest.raises(FileExistsError):
        call_cli(monkeypatch, "race", "--questions", "rules.yaml", "--retrieval-only")
    assert path.read_text() == "Manually graded"
    assert list(datasets.iterdir()) == [path]
