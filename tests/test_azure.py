import os
from datetime import date
from types import SimpleNamespace
from unittest.mock import Mock

import pytest
from openai import OpenAIError

from pph21 import azure
from pph21.answer import Draft, Query, Statement
from pph21.clauses import valid_clauses


def test_period_filter_has_an_exclusive_end():
    assert azure.period_filter(date(2024, 1, 1)) == (
        "valid_from le 2024-01-01T00:00:00Z and (valid_to eq null or valid_to gt 2024-01-01T00:00:00Z)"
    )


@pytest.mark.parametrize("period", [date(2024, 1, 1), None])
def test_search_index_returns_ranked_article_ids(monkeypatch, period):
    client = Mock()
    client.search.return_value = [{"id": "pp-58-2023_2"}, {"id": "pmk-168-2023_15"}, {"id": "pp-58-2023_2"}]
    get_client = Mock(return_value=client)
    monkeypatch.setattr(azure, "search_client", get_client)
    monkeypatch.setattr(azure, "_embed", lambda texts: [[1.0]])

    assert azure.search_index("Pertanyaan", period, "pasal-test", 3) == [
        "pp-58-2023/2", "pmk-168-2023/15", "pp-58-2023/2",
    ]
    get_client.assert_called_once_with("pasal-test")
    args, kwargs = client.search.call_args
    assert args == ("Pertanyaan",)
    assert kwargs["select"] == ["id"]
    assert kwargs["top"] == 3
    assert kwargs["filter"] == (azure.period_filter(period) if period else None)


def fake_openai(monkeypatch, parsed):
    response = SimpleNamespace(output_parsed=parsed, usage=SimpleNamespace(input_tokens=300, output_tokens=100))
    client = SimpleNamespace(responses=SimpleNamespace(parse=lambda **_: response))
    monkeypatch.setattr(azure, "openai_client", lambda: client)


def test_tokens_are_counted_across_calls(monkeypatch):
    fake_openai(monkeypatch, Query(in_scope=False, needs_amount=False, needs_rules=False, cases=[]))
    model = azure.AzureModel()
    model.parse("Pertanyaan", date(2026, 12, 4))
    model.parse("Pertanyaan", date(2026, 12, 4))
    assert (model.input_tokens, model.output_tokens) == (600, 200)


def test_refused_response_is_an_openai_error(monkeypatch):
    fake_openai(monkeypatch, None)
    with pytest.raises(OpenAIError):
        azure.AzureModel().parse("Pertanyaan", date(2026, 12, 4))


@pytest.mark.parametrize("cited", ["pmk-168-2023/21(1)", "[pmk-168-2023/21]"])
def test_cited_ids_are_reduced_to_the_article(monkeypatch, cited):
    statement = Statement(period="2025-12", text="Kembalikan selisihnya.", clauses=[cited])
    fake_openai(monkeypatch, Draft(statements=[statement], unanswered=[]))
    draft = azure.AzureModel().write("Pertanyaan", {"2025-12": []}, [])
    assert draft.statements[0].clauses == ["pmk-168-2023/21"]


@pytest.mark.skipif("AZURE_SEARCH_ENDPOINT" not in os.environ, reason="Azure belum diatur")
@pytest.mark.parametrize("period", [date(2023, 12, 1), date(2024, 1, 1)])
def test_index_matches_valid_clauses(period):
    found = azure.search_client("pasal").search("*", filter=azure.period_filter(period), select=["id"], top=100)
    assert {doc["id"].replace("_", "/") for doc in found} == {clause.id for clause in valid_clauses(period)}


@pytest.mark.parametrize("rewrite", [False, True])
def test_parse_only_requests_concept_queries_for_rewrite(monkeypatch, rewrite):
    model = azure.AzureModel(rewrite=rewrite)

    def ask(instructions, question, schema, effort):
        assert ("search_queries" in schema.model_fields) is rewrite
        assert ("search_queries" in instructions) is rewrite
        data = {"search_queries": ["tarif"]} if rewrite else {}
        return schema(in_scope=True, needs_amount=False, needs_rules=True, cases=[], **data)

    monkeypatch.setattr(model, "_ask", ask)
    query = model.parse("Aturannya?", date(2026, 12, 4))
    assert query.search_queries == (["tarif"] if rewrite else [])


def test_ayat_search_returns_parent_ids_in_hit_order(monkeypatch):
    client = Mock()
    client.search.return_value = [{"article": "a/1"}, {"article": "a/1"}, {"article": "b/2"}]
    monkeypatch.setattr(azure, "search_client", lambda index: client)
    monkeypatch.setattr(azure, "_embed", lambda texts: [[1.0]])
    assert azure.search_index("Q", None, "ayat", 20) == ["a/1", "a/1", "b/2"]
    assert client.search.call_args.kwargs["select"] == ["article"]


def test_rerank_returns_ranked_ids_and_counts_tokens(monkeypatch):
    candidates = valid_clauses(date(2024, 1, 1))[:2]
    ids = [c.id for c in reversed(candidates)]
    fake_openai(monkeypatch, azure.Ranking(ids=ids))
    model = azure.AzureModel()
    assert model.rerank("Pertanyaan", candidates) == ids
    assert (model.input_tokens, model.output_tokens) == (300, 100)


def test_parse_reads_an_opening_month_as_the_tax_period(monkeypatch):
    model = azure.AzureModel()
    seen = []

    def ask(instructions, question, schema, effort):
        seen.append(instructions)
        return schema(in_scope=True, needs_amount=False, needs_rules=True, cases=[])

    monkeypatch.setattr(model, "_ask", ask)
    model.parse("Pada Agustus 2025, pasal mana yang mengatur saat PPh 21 atas gaji terutang?", date(2026, 12, 4))
    assert "membuka pertanyaan" in seen[0] and "bulan pegawai menikah" in seen[0]


@pytest.mark.skipif("AZURE_OPENAI_ENDPOINT" not in os.environ, reason="Azure belum diatur")
@pytest.mark.parametrize("question, periods", [
    ("Pada Agustus 2025, pasal mana yang mengatur saat PPh 21 atas gaji terutang?", [(2025, 8)]),
    ("Pegawai kami menikah pada Mei 2024. Untuk masa pajak Oktober 2024, status PTKP mana yang dipakai?", [(2024, 10)]),
])
def test_parse_finds_the_tax_period_with_azure(question, periods):
    query = azure.AzureModel().parse(question, date(2026, 12, 4))
    assert [(c.year, c.month) for c in query.cases] == periods
