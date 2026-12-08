import sys

import pytest
import yaml

from evals import run
from evals.judge import JudgeError, Verdict
from pph21.answer import Answer, Part


def test_judged_run_scores_only_rule_answers_and_reports_cost(tmp_path, monkeypatch):
    article = "pmk-168-2023/8"
    rule = dict(id="rule", question="Aturan?", kind="rule", answer="Rujukan", clauses={"2024-01": [article]})
    clarify = dict(id="clarify", question="Bulan?", kind="clarify", answer="Sebutkan bulan.", clauses={})
    (tmp_path / "dev.yaml").write_text(yaml.safe_dump([rule, clarify]))
    monkeypatch.setattr(run, "_HERE", tmp_path)
    calls = []
    client = object()

    def judge(client_arg, question, reference, answer, cited):
        assert client_arg is client and reference == rule["answer"]
        assert "`TER`" in answer and "`pp-58-2023/2`" in answer
        assert set(cited) == {article} and cited[article]
        calls.append(question)
        return Verdict(False, "Syarat terlewat.", 0.004)

    def answer(question, *args):
        if question == rule["question"]:
            return Answer(status="answered", parts=[Part(period="2024-01", text="Gunakan `TER`.", clauses=[article])],
                          unanswered=["Bagaimana dengan `pp-58-2023/2`?"])
        return Answer(status="clarify")

    monkeypatch.setattr(run, "require_calibrated", lambda: calls.append("calibrated"))
    monkeypatch.setattr(run, "live_judge", lambda: client)
    monkeypatch.setattr(run, "judge_answer", judge)
    monkeypatch.setattr(run, "answer", answer)
    monkeypatch.setattr(run, "search_index", lambda *args: [article])
    monkeypatch.setattr(sys, "argv", ["evals.run", "hasil", "--judge", "--questions", "dev.yaml", "--reps", "2"])
    run.main()
    report = (tmp_path / "runs" / "hasil.md").read_text()
    assert calls == ["calibrated", "Aturan?", "Aturan?"]
    assert report.count("Syarat terlewat.") == 2
    assert "2 dari 2" in report and "0 dari 2 lulus, 0 perlu dinilai" in report
    assert "$0.008000" in report and "$0.002000" in report


def test_failed_calibration_prevents_reading_questions_or_spending_tokens(tmp_path, monkeypatch):
    def uncalibrated():
        raise SystemExit("Belum dikalibrasi")

    monkeypatch.setattr(run, "_HERE", tmp_path)
    monkeypatch.setattr(run, "require_calibrated", uncalibrated)
    monkeypatch.setattr(run, "load_questions", lambda *args: pytest.fail("read questions before calibration"))
    monkeypatch.setattr(run, "live_judge", lambda: pytest.fail("initialized judge before calibration"))
    monkeypatch.setattr(sys, "argv", ["evals.run", "ditolak", "--judge"])
    with pytest.raises(SystemExit, match="Belum dikalibrasi"):
        run.main()
    assert not (tmp_path / "runs" / "ditolak.md").exists()


def test_judge_error_keeps_the_report_and_leaves_the_answer_for_manual_grading(tmp_path, monkeypatch):
    article = "pmk-168-2023/8"
    rule = dict(id="rule", question="Aturan?", kind="rule", answer="Rujukan", clauses={"2024-01": [article]})
    (tmp_path / "dev.yaml").write_text(yaml.safe_dump([rule]))
    monkeypatch.setattr(run, "_HERE", tmp_path)
    verdicts = iter([JudgeError("tidak sah"), Verdict(True, "Sesuai rujukan.", 0.001)])

    def judge(*args):
        verdict = next(verdicts)
        if isinstance(verdict, Exception):
            raise verdict
        return verdict

    answered = Answer(status="answered", parts=[Part(period="2024-01", text="Gunakan TER.", clauses=[article])])
    monkeypatch.setattr(run, "require_calibrated", lambda: None)
    monkeypatch.setattr(run, "live_judge", lambda: object())
    monkeypatch.setattr(run, "judge_answer", judge)
    monkeypatch.setattr(run, "answer", lambda *args: answered)
    monkeypatch.setattr(run, "search_index", lambda *args: [article])
    monkeypatch.setattr(sys, "argv", ["evals.run", "judge-gagal", "--judge", "--questions", "dev.yaml", "--reps", "2"])
    run.main()
    report = (tmp_path / "runs" / "judge-gagal.md").read_text()
    assert "1 dari 2 lulus, 1 perlu dinilai" in report
    assert "Judge gagal: GALAT JudgeError: tidak sah" in report
    assert "- [ ] benar dan didukung kutipan" in report and "Sesuai rujukan." in report
    assert "| Galat pencarian atau judge | 1 | 0 |" in report
