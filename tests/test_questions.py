from collections import Counter
from datetime import date
from pathlib import Path

import pytest
import yaml

from pph21.calculator import monthly_tax
from pph21.clauses import valid_clauses


def _load(name):
    path = Path(__file__).resolve().parents[1] / "evals" / name
    return yaml.safe_load(path.read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def questions():
    return _load("questions.yaml")


def test_question_mix(questions):
    assert Counter(q["kind"] for q in questions) == {
        "rule": 10, "calculation": 8, "comparison": 5, "clarify": 4, "out_of_scope": 3,
    }
    assert len({q["id"] for q in questions}) == len(questions)
    assert all(q["question"].strip() and q["answer"].strip() for q in questions)


def test_rule_questions_cover_both_regimes(questions):
    periods = [q["periods"] for q in questions if q["kind"] == "rule"]
    assert all(len(p) == 1 for p in periods)
    assert sum(p[0] < "2024-01" for p in periods) == 5


def test_required_clauses_apply_to_each_period(questions):
    for q in questions:
        if q["kind"] == "clarify":
            assert not q["periods"], q["id"]
        if q["kind"] == "comparison":
            assert len(set(q["periods"])) == 2, q["id"]
        # Kutipan soal hitungan berasal dari kalkulator, bukan dari pencarian.
        if q["kind"] in {"clarify", "out_of_scope"} or "amounts" in q:
            assert not q["clauses"], q["id"]
            continue
        assert q["periods"] and set(q["periods"]) == set(q["clauses"]), q["id"]
        for period, required in q["clauses"].items():
            valid = {clause.id for clause in valid_clauses(date.fromisoformat(period + "-01"))}
            assert required and set(required) <= valid, (q["id"], period)


def test_new_questions_cite_articles_in_force():
    test_required_clauses_apply_to_each_period(_load("new_questions.yaml"))


def test_holdout_questions_are_new_and_varied():
    holdout = _load("holdout_questions.yaml")
    assert [q["id"] for q in holdout] == [f"uji-{n:02d}" for n in range(1, 21)]
    assert {q["kind"] for q in holdout} == {"rule", "comparison"}
    assert all(q["question"].strip() and q["answer"].strip() for q in holdout)
    assert all(len(q["periods"]) == 1 for q in holdout if q["kind"] == "rule")
    years = {period[:4] for q in holdout for period in q["periods"]}
    assert {"2022", "2023", "2024", "2025"} <= years
    assert sum(
        len({article for articles in q["clauses"].values() for article in articles}) > 1
        for q in holdout
    ) >= 6
    assert any(len(set(articles)) > 1 for q in holdout for articles in q["clauses"].values())
    seen = {q["question"] for name in ("questions.yaml", "new_questions.yaml") for q in _load(name)}
    texts = {q["question"] for q in holdout}
    assert len(texts) == len(holdout)
    assert texts.isdisjoint(seen)
    test_required_clauses_apply_to_each_period(holdout)


def test_reference_amounts_match_calculator(questions):
    for q in questions:
        if q["kind"] == "calculation" or "amounts" in q:
            assert set(q["amounts"]) == set(q["periods"]), q["id"]
            for period, case in q["amounts"].items():
                actual = monthly_tax(
                    case["gross"], case["pension"], case["status"],
                    date.fromisoformat(period + "-01"),
                )
                assert actual.amount == case["amount"], (q["id"], period)
