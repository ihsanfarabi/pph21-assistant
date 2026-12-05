from fastapi.testclient import TestClient
from openai import OpenAIError

from pph21.answer import Answer, Part
from pph21.api import create_app


def post(ask, question="Berapa potongannya?"):
    return TestClient(create_app(ask)).post("/ask", json={"question": question})


def test_answer_includes_its_sources():
    part = Part(period="2024-01", text="Rp200.000", clauses=["pp-58-2023/2"], amount=200_000)
    body = post(lambda question: Answer(status="answered", parts=[part])).json()
    assert body["parts"][0]["amount"] == 200_000
    assert [source["id"] for source in body["sources"]] == ["pp-58-2023/2"]
    assert body["sources"][0]["url"].startswith("https://")


def test_question_length_is_checked():
    ask = lambda question: Answer(status="not_found")
    assert post(ask, "").status_code == 422
    assert post(ask, "a" * 1001).status_code == 422


def test_azure_failure_is_reported():
    def ask(question):
        raise OpenAIError("limit")
    response = post(ask)
    assert response.status_code == 503
    assert "Coba lagi" in response.json()["detail"]


def test_unavailable_search_returns_503():
    from azure.core.exceptions import ServiceRequestError

    def ask(question):
        raise ServiceRequestError("Pencarian tidak tersedia")

    assert post(ask).status_code == 503


def test_repeated_citation_has_one_source():
    part = Part(period="2024-01", text="Contoh.", clauses=["pp-58-2023/2"])
    response = post(lambda _: Answer(status="answered", parts=[part, part]))
    assert response.status_code == 200
    sources = response.json()["sources"]
    assert len(sources) == 1
    assert set(sources[0]) == {"id", "article", "text", "url", "page"}
    assert sources[0]["article"] == 2 and sources[0]["text"].strip()


def test_whitespace_only_question_is_rejected():
    assert post(lambda _: Answer(status="clarify"), "   ").status_code == 422


def ask_times(count, visitors, **limits):
    client = TestClient(create_app(lambda _: Answer(status="clarify"), **limits))
    return [
        client.post("/ask", json={"question": "Halo?"}, headers={"X-Forwarded-For": visitors[i % len(visitors)]}).status_code
        for i in range(count)
    ]


def test_each_visitor_has_a_daily_limit():
    assert ask_times(3, ["1.1.1.1"], visitor_limit=2, daily_limit=10) == [200, 200, 429]


def test_one_visitor_does_not_use_up_another_visitors_limit():
    assert ask_times(4, ["1.1.1.1", "2.2.2.2"], visitor_limit=2, daily_limit=10) == [200] * 4


def test_all_visitors_share_a_daily_limit():
    assert ask_times(3, ["1.1.1.1", "2.2.2.2", "3.3.3.3"], visitor_limit=2, daily_limit=2) == [200, 200, 429]


def test_visitor_cannot_avoid_the_limit_with_a_forged_address():
    # Container Apps appends the real address after whatever the visitor sent.
    assert ask_times(2, ["9.9.9.9, 1.1.1.1", "8.8.8.8, 1.1.1.1"], visitor_limit=1, daily_limit=10) == [200, 429]


def test_limit_resets_the_next_day(monkeypatch):
    from pph21 import api

    days = iter([1, 1, 2])
    monkeypatch.setattr(api, "_today", lambda: next(days))
    assert ask_times(3, ["1.1.1.1"], visitor_limit=1, daily_limit=10) == [200, 429, 200]


def test_invalid_question_does_not_use_up_the_limit():
    client = TestClient(create_app(lambda _: Answer(status="clarify"), visitor_limit=1, daily_limit=1))
    assert client.post("/ask", json={"question": ""}).status_code == 422
    assert client.post("/ask", json={"question": "Halo?"}).status_code == 200


def test_web_page_is_served():
    response = TestClient(create_app(lambda _: Answer(status="clarify"))).get("/")
    assert response.status_code == 200 and "Tanya aturan PPh 21" in response.text


def test_worksheet_and_read_data_are_sent_to_the_page():
    from datetime import date

    from pph21.answer import Case
    from pph21.calculator import monthly_tax

    tax = monthly_tax(10_000_000, 0, "K/0", date(2024, 1, 1))
    part = Part(period="2024-01", text="Potong Rp200.000.", clauses=list(tax.clauses), amount=tax.amount, steps=list(tax.steps))
    read = Case(year=2024, month=1, gross=10_000_000, pension=None, status="K/0", withheld=None)
    body = post(lambda _: Answer(status="answered", parts=[part], cases=[read])).json()
    assert body["parts"][0]["steps"][-1] == {
        "label": "Potong bulan ini", "value": "Rp200.000", "clause": "pmk-168-2023/15",
        "note": "10.000.000 × 2%", "kind": "total",
    }
    assert body["cases"][0]["gross"] == 10_000_000 and body["missing"] == []
    assert {step["clause"] for step in body["parts"][0]["steps"]} <= {source["id"] for source in body["sources"]}
