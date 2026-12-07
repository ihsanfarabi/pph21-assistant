"""Retrieve articles for a payroll question and its tax period."""

from collections.abc import Callable
from datetime import date
from functools import cache

from .clauses import Clause, load_clauses, valid_clauses

Find = Callable[[str, date | None, str, int], list[str]]


@cache
def _clauses_by_id() -> dict[str, Clause]:
    return {clause.id: clause for clause in load_clauses()}


class Retriever:
    def __init__(
        self, find: Find, options: frozenset[str] = frozenset(),
        rerank: Callable[[str, list[Clause]], list[str]] | None = None,
    ) -> None:
        if unknown := options - {"rewrite", "ayat", "rerank"}:
            raise ValueError(f"Unknown retrieval options: {', '.join(sorted(unknown))}")
        self.find = find
        self.options = options
        self.rerank = rerank

    def __call__(self, texts: list[str], period: date | None) -> list[Clause]:
        ids = self.find(texts[0], period, "pasal", 5)
        clauses = _clauses_by_id()
        return [clauses[clause_id] for clause_id in ids]


def context_search(texts: list[str], period: date | None) -> list[Clause]:
    return valid_clauses(period) if period is not None else load_clauses()
