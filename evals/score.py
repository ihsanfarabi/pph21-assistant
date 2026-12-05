"""Score retrieval and deterministic answers for the PPh 21 evaluation set."""

from datetime import date

from pph21.answer import Answer
from pph21.calculator import monthly_tax


def missing_clauses(question: dict, hits: dict[str, list[str]]) -> list[str]:
    missing = []
    for period, required in question["clauses"].items():
        top_five = hits.get(period, [])[:5]
        missing.extend(clause for clause in required if clause not in top_five)
    return missing


def passed(question: dict, answer: Answer) -> bool | None:
    """Return None for an answered rule or comparison that needs human review."""
    kind = question["kind"]
    if "amounts" in question:
        if answer.status != "answered":
            return False
        expected = question["amounts"]
        amounts = [part for part in answer.parts if part.amount is not None]
        if len(amounts) != len(expected) or {part.period for part in amounts} != expected.keys():
            return False
        for part in amounts:
            case = expected[part.period]
            tax = monthly_tax(case["gross"], case["pension"], case["status"], date.fromisoformat(part.period + "-01"))
            if part.amount != case["amount"] or set(part.clauses) != set(tax.clauses):
                return False
        return True
    if kind == "clarify":
        return answer.status == "clarify" and not answer.parts
    if kind == "out_of_scope":
        return answer.status == "not_found" and not answer.parts
    if kind in {"rule", "comparison"} and answer.status == "answered":
        return None
    return False
