"""Retrieve articles for a payroll question and its tax period."""

from collections.abc import Callable
from datetime import date
from functools import cache

from .clauses import Clause, load_clauses, valid_clauses

Find = Callable[[str, date | None, str, int], list[str]]


@cache
def _clauses_by_id() -> dict[str, Clause]:
    return {clause.id: clause for clause in load_clauses()}


def rrf(rankings: list[list[str]], k: int = 60) -> list[str]:
    """Combine reciprocal ranks. Break ties by the first appearance across rankings."""
    scores: dict[str, float] = {}
    for ranking in rankings:
        for rank, article in enumerate(dict.fromkeys(ranking), 1):
            scores[article] = scores.get(article, 0.0) + 1 / (k + rank)
    return sorted(scores, key=scores.__getitem__, reverse=True)


class Retriever:
    def __init__(
        self, find: Find, options: frozenset[str] = frozenset(),
        rerank: Callable[[str, list[Clause]], list[str]] | None = None,
    ) -> None:
        if unknown := options - {"rewrite", "ayat", "rerank"}:
            raise ValueError(f"Unknown retrieval options: {', '.join(sorted(unknown))}")
        if "rerank" in options and rerank is None:
            raise ValueError("The rerank option requires a reranker.")
        self.find = find
        self.options = options
        self.rerank = rerank if "rerank" in options else None

    def _ranking(self, text: str, period: date | None, depth: int) -> list[str]:
        if "ayat" not in self.options:
            return self.find(text, period, "pasal", depth)
        top = depth * 4
        while True:
            hits = self.find(text, period, "ayat", top)
            articles = list(dict.fromkeys(hits))
            if len(articles) >= depth or len(hits) < top or top == 1000:
                return articles[:depth]
            top = min(top * 2, 1000)

    def __call__(self, texts: list[str], period: date | None) -> list[Clause]:
        depth = 20 if self.rerank is not None else 5
        if "rewrite" in self.options:
            ids = rrf([self._ranking(text, period, depth) for text in texts])[:depth]
        else:
            ids = self._ranking(texts[0], period, depth)
        clauses = _clauses_by_id()
        if self.rerank is not None and ids:
            candidates = {cid: clauses[cid] for cid in ids}
            preferred = self.rerank(texts[0], list(candidates.values()))
            selected = [cid for cid in preferred if cid in candidates]
            ids = list(dict.fromkeys([*selected, *candidates]))
        return [clauses[cid] for cid in ids[:5]]


def context_search(texts: list[str], period: date | None) -> list[Clause]:
    return valid_clauses(period) if period is not None else load_clauses()
