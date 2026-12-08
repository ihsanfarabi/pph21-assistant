import csv
import json
from types import SimpleNamespace
from unittest.mock import Mock

import pytest
import yaml

from evals import check_judge, judge
from evals.judge import JudgeError, Verdict, judge_answer
from evals.make_labels import form_rows
from pph21.clauses import load_clauses


def fake_client(*outputs, cost=None):
    client = Mock()
    client.chat.completions.create.side_effect = [
        SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=output), finish_reason="stop")],
                        usage=SimpleNamespace(cost=cost)) for output in outputs
    ]
    return client


def test_verdict_uses_strict_schema_and_sends_only_grading_material():
    client = fake_client('{"passed": true, "reason": "ok"}', cost=0.001)
    cited = {"pmk-168-2023/8": "Dasar pengenaan"}
    assert judge_answer(client, "Q", "R", "A", cited) == Verdict(True, "ok", 0.001)
    request = client.chat.completions.create.call_args.kwargs
    schema = request["response_format"]["json_schema"]
    assert schema["strict"] and schema["schema"]["additionalProperties"] is False
    assert set(schema["schema"]["required"]) == {"passed", "reason"}
    assert request["messages"][0]["content"] == judge.INSTRUCTIONS
    assert json.loads(request["messages"][1]["content"]) == {
        "question": "Q", "reference": "R", "answer": "A", "cited": cited,
    }


@pytest.mark.parametrize("invalid", ["bukan json", '[]', '{"passed": "false", "reason": "ok"}',
                                     '{"passed": true, "reason": "ok", "extra": 1}'])
def test_invalid_verdict_is_retried_once_with_both_costs(invalid):
    client = fake_client(invalid, '{"reason":"x","passed":false}', cost=0.002)
    assert judge_answer(client, "Q", "R", "A", {}) == Verdict(False, "x", 0.004)
    with pytest.raises(JudgeError):
        judge_answer(fake_client(invalid, invalid), "Q", "R", "A", {})


def test_missing_cost_defaults_to_zero():
    assert judge_answer(fake_client('{"reason":"x","passed":false}'), "Q", "R", "A", {}).cost == 0


def test_agreement_counts_matching_labels():
    rows = [{"human_passed": "ya"}, {"human_passed": "tidak"}]
    assert check_judge.agreement(rows, [Verdict(True, "", 0), Verdict(True, "", 0)]) == 1
    with pytest.raises(ValueError):
        check_judge.agreement(rows, [Verdict(True, "", 0)])


@pytest.fixture
def calibration(tmp_path, monkeypatch):
    labels = tmp_path / "labels.csv"
    runs = tmp_path / "runs"
    runs.mkdir()
    monkeypatch.setattr(check_judge, "LABELS", labels)
    monkeypatch.setattr(check_judge, "RUNS", runs)
    rows = form_rows()
    for row in rows:
        row["human_passed"] = "ya"  # Synthetic labels for offline tests only.
        row["human_reason"] = "Contoh penilaian untuk tes."

    def save():
        with labels.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=rows[0])
            writer.writeheader()
            writer.writerows(rows)

    save()
    return rows, save, runs


@pytest.mark.parametrize("flaw", ["blank", "other_label", "blank_reason", "missing", "duplicate", "unknown", "edited"])
def test_invalid_form_stops_before_requesting_client(calibration, monkeypatch, flaw):
    rows, save, runs = calibration
    if flaw == "blank":
        rows[0]["human_passed"] = ""
    elif flaw == "other_label":
        rows[0]["human_passed"] = "yes"
    elif flaw == "blank_reason":
        rows[0]["human_reason"] = "   "
    elif flaw == "missing":
        rows.pop()
    elif flaw == "duplicate":
        rows[0] = rows[1].copy()
    elif flaw == "unknown":
        rows[0]["run"] = "unknown"
    else:
        rows[0]["reference"] += "?"
    save()
    monkeypatch.setattr(check_judge, "live_judge", lambda: pytest.fail("requested a client"))
    with pytest.raises(SystemExit):
        check_judge.calibrate("invalid")
    assert not list(runs.iterdir())


@pytest.mark.parametrize("matched", [17, 18])
def test_calibration_threshold_and_current_evidence(calibration, monkeypatch, matched):
    rows, save, runs = calibration
    with pytest.raises(SystemExit):
        check_judge.require_calibrated()
    client = fake_client(*(json.dumps({"reason": "alasan", "passed": i < matched}) for i in range(20)), cost=0.002)
    monkeypatch.setattr(check_judge, "live_judge", lambda: client)
    assert check_judge.calibrate("offline") is (matched >= 18)
    report = (runs / "judge-offline.md").read_text()
    assert "Biaya judge total: $0.04000000" in report
    assert f"{matched} dari 20 cocok" in report
    assert report.count("alasan") == 20
    dataset = {q["id"]: q for name in ("questions.yaml", "new_questions.yaml")
               for q in yaml.safe_load((check_judge.HERE / name).read_text())}
    clauses = {c.id: c.text for c in load_clauses()}
    for row, call in zip(rows, client.chat.completions.create.call_args_list, strict=True):
        material = json.loads(call.kwargs["messages"][1]["content"])
        assert material["question"] == dataset[row["id"]]["question"]
        assert material["cited"] == {i: clauses[i] for i in check_judge.cited_ids(row["answer"])}
    with pytest.raises(FileExistsError):
        check_judge.calibrate("offline")
    if matched < 18:
        with pytest.raises(SystemExit):
            check_judge.require_calibrated()
        return
    check_judge.require_calibrated()
    report_path = runs / "judge-offline.md"
    for forged in (report.replace("- ok ", "- FAIL ", 1), report.replace("18 dari 20", "20 dari 20")):
        report_path.write_text(forged)
        with pytest.raises(SystemExit):
            check_judge.require_calibrated()
    report_path.write_text(report)
    for attr in ("INSTRUCTIONS", "JUDGE_MODEL"):
        with monkeypatch.context() as patch:
            patch.setattr(judge, attr, "other")
            with pytest.raises(SystemExit):
                check_judge.require_calibrated()
    rows[0]["human_passed"] = "tidak"
    save()
    with pytest.raises(SystemExit):
        check_judge.require_calibrated()


def test_interrupted_calibration_releases_report_name(calibration, monkeypatch):
    _, _, runs = calibration
    monkeypatch.setattr(check_judge, "live_judge", lambda: fake_client("bad", "bad"))
    with pytest.raises(JudgeError):
        check_judge.calibrate("retry")
    assert not (runs / "judge-retry.md").exists()
