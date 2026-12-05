from datetime import date

from evals.score import missing_clauses, passed
from pph21.answer import Answer, Part
from pph21.calculator import monthly_tax

CALCULATION = {
    "kind": "calculation", "clauses": {},
    "amounts": {"2024-12": {"gross": 10_000_000, "pension": 100_000, "status": "K/0", "amount": 515_000}},
}


def calculated(amount, clauses):
    return Answer(status="answered", parts=[Part(period="2024-12", text="", clauses=list(clauses), amount=amount)])


def test_required_clause_must_be_in_the_first_five():
    question = {"clauses": {"2024-01": ["a/1", "b/2"]}}
    assert missing_clauses(question, {"2024-01": ["a/1", "c/1", "c/2", "c/3", "c/4", "b/2"]}) == ["b/2"]


def test_calculation_needs_exact_amount_and_calculator_clauses():
    clauses = monthly_tax(10_000_000, 100_000, "K/0", date(2024, 12, 1)).clauses
    assert passed(CALCULATION, calculated(515_000, clauses)) is True
    assert passed(CALCULATION, calculated(515_001, clauses)) is False
    assert passed(CALCULATION, calculated(515_000, ["pp-58-2023/2"])) is False


def test_other_kinds():
    assert passed({"kind": "clarify"}, Answer(status="clarify")) is True
    assert passed({"kind": "out_of_scope"}, Answer(status="answered")) is False
    assert passed({"kind": "rule"}, Answer(status="answered")) is None
    assert passed({"kind": "rule"}, Answer(status="not_found")) is False


def test_numeric_comparison_requires_one_amount_for_each_period():
    question = {**CALCULATION, "kind": "comparison", "amounts": {
        **CALCULATION["amounts"],
        "2024-01": {"gross": 10_000_000, "pension": 100_000, "status": "K/0", "amount": 200_000},
    }}
    december = monthly_tax(10_000_000, 100_000, "K/0", date(2024, 12, 1))
    january = monthly_tax(10_000_000, 100_000, "K/0", date(2024, 1, 1))
    result = calculated(515_000, december.clauses)
    assert passed(question, result) is False
    result.parts.append(Part(period="2024-01", text="", clauses=list(january.clauses), amount=200_000))
    assert passed(question, result) is True
    result.parts.append(result.parts[0].model_copy(update={"amount": 1}))
    assert passed(question, result) is False


def test_hits_from_other_period_do_not_count():
    assert missing_clauses({"clauses": {"2023-12": ["a/1"]}}, {"2024-01": ["a/1"]}) == ["a/1"]
