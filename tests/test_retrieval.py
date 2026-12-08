from datetime import date

import pytest

from pph21.clauses import load_clauses, valid_clauses
from pph21.retrieval import Retriever, context_search, rrf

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


def test_rrf_rewards_ids_found_by_several_queries():
    assert rrf([["a", "b"], ["b", "c"]]) == ["b", "a", "c"]


def test_rrf_of_one_ranking_keeps_it():
    assert rrf([IDS]) == IDS


def test_rewrite_searches_every_text_and_fuses():
    rankings = {"Q": IDS[:5], "PTKP": [IDS[6], IDS[6], IDS[1]]}
    calls = []

    def find(text, period, index, top):
        calls.append(text)
        return rankings[text][:top]

    found = Retriever(find, frozenset({"rewrite"}))(["Q", "PTKP"], None)
    assert calls == ["Q", "PTKP"]
    assert found[0].id == IDS[1] and len(found) == 5


@pytest.mark.parametrize("ranking", [
    [IDS[0], IDS[0], IDS[1], IDS[0], IDS[2], IDS[3], IDS[3], IDS[4], IDS[5]],
    [IDS[0]] * 20 + IDS[1:],
])
def test_ayat_hits_collapse_to_distinct_articles(ranking):
    find, calls = recording_find(ranking)
    found = Retriever(find, frozenset({"ayat"}))(["Q"], None)
    assert [clause.id for clause in found] == IDS[:5]
    assert calls[0][2:] == ("ayat", 20)


def test_raw_preserves_the_index_ranking_including_duplicates():
    ranking = [IDS[0], IDS[0], *IDS[1:4]]
    find, _ = recording_find(ranking)
    assert [c.id for c in Retriever(find)(["Q"], None)] == ranking


def test_rerank_sees_twenty_candidates_and_returns_five_distinct():
    period = date(2024, 1, 1)
    many = [c.id for c in valid_clauses(period)][:20]
    find, calls = recording_find(many)

    def rerank(question, candidates):
        assert question == "Q"
        assert [c.id for c in candidates] == many
        return ["bukan-pasal/1", many[7], many[7], many[3]]

    found = Retriever(find, frozenset({"rerank"}), rerank)(["Q"], period)
    assert calls == [("Q", period, "pasal", 20)]
    assert [c.id for c in found] == [many[7], many[3], many[0], many[1], many[2]]


def test_rerank_option_needs_a_reranker():
    with pytest.raises(ValueError):
        Retriever(lambda *args: [], frozenset({"rerank"}))


def test_rerank_skips_an_empty_candidate_set():
    find, calls = recording_find([])
    search = Retriever(find, frozenset({"rerank"}), lambda *args: pytest.fail("No candidates to rank"))
    assert search(["Q"], None) == []
    assert calls == [("Q", None, "pasal", 20)]
