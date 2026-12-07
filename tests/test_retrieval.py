from datetime import date

import pytest

from pph21.clauses import load_clauses, valid_clauses
from pph21.retrieval import Retriever, context_search

IDS = [
    "pmk-168-2023/8", "pmk-168-2023/15", "pp-58-2023/2", "pmk-168-2023/1",
    "pmk-168-2023/2", "pmk-168-2023/3", "pmk-168-2023/4",
]


def recording_find(ranking):
    calls = []

    def find(text, period, index, top):
        calls.append((text, period, index, top))
        return ranking[:top]

    return find, calls


def test_raw_searches_the_question_only_and_keeps_order():
    find, calls = recording_find(IDS)
    period = date(2024, 1, 1)
    found = Retriever(find)(["Pertanyaan", "kueri lain"], period)
    assert [clause.id for clause in found] == IDS[:5]
    assert calls == [("Pertanyaan", period, "pasal", 5)]


def test_unknown_option_is_rejected():
    with pytest.raises(ValueError):
        Retriever(lambda *args: [], frozenset({"semantic"}))


def test_context_search_returns_every_article_in_force():
    period = date(2024, 1, 1)
    assert context_search(["q"], period) == valid_clauses(period)
    assert context_search(["q"], None) == load_clauses()
