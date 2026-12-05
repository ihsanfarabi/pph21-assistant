import os
from datetime import date
from types import SimpleNamespace

import pytest
from openai import OpenAIError

from pph21 import azure
from pph21.answer import Draft, Query, Statement
from pph21.clauses import valid_clauses


def test_period_filter_has_an_exclusive_end():
    assert azure.period_filter(date(2024, 1, 1)) == (
        "valid_from le 2024-01-01T00:00:00Z and (valid_to eq null or valid_to gt 2024-01-01T00:00:00Z)"
    )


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
    found = azure.search_client().search("*", filter=azure.period_filter(period), select=["id"], top=100)
    assert {doc["id"].replace("_", "/") for doc in found} == {clause.id for clause in valid_clauses(period)}
