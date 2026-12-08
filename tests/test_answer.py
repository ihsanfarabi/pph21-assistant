from datetime import date

import pytest

from pph21.answer import Case, Draft, Query, Statement, answer
from pph21.clauses import valid_clauses

TODAY = date(2026, 12, 4)


class FakeModel:
    def __init__(self, query, *statements):
        self.query, self.draft = query, Draft(statements=list(statements), unanswered=[])

    def parse(self, question, today):
        return self.query

    def write(self, question, hits, facts):
        self.facts = facts
        return self.draft


def case(year=2024, month=1, gross=10_000_000, pension=100_000, status="K/0", withheld=None):
    return Case(year=year, month=month, gross=gross, pension=pension, status=status, withheld=withheld)


def amounts(*cases):
    return Query(in_scope=True, needs_amount=True, needs_rules=False, cases=list(cases))


def rules(*cases):
    return Query(in_scope=True, needs_amount=False, needs_rules=True, cases=list(cases))


def ask(query, *statements, question="Pertanyaan"):
    return answer(question, FakeModel(query, *statements), lambda text, period: valid_clauses(period), TODAY)


def test_main_example():
    result = ask(amounts(case(2023, 11), case(2024, 1)))
    assert [(p.period, p.amount) for p in result.parts] == [("2023-11", 226_250), ("2024-01", 200_000)]
    assert "pmk-252-2008/13" in result.parts[0].clauses
    assert "Rp226.250" in result.parts[0].text


def test_search_receives_the_question_first():
    seen = []

    def search(texts, period):
        seen.append(texts)
        return valid_clauses(period)

    answer("Pertanyaan", FakeModel(rules(case())), search, TODAY)
    assert seen == [["Pertanyaan"]]


def test_negative_amount_is_a_refund():
    part = ask(amounts(case(2024, 12, 17_000_000, 0))).parts[0]
    assert part.amount == -35_000
    assert "Kembalikan Rp35.000" in part.text


@pytest.mark.parametrize("query, word", [
    (rules(case(year=None)), "tahun"),
    (rules(case(month=None)), "bulan"),
    (rules(), "bulan dan tahun"),
    (amounts(case(2023, 11, pension=None)), "iuran pensiun"),
    (amounts(case(2024, 12, pension=None)), "iuran pensiun"),
    (amounts(case(gross=None)), "gaji bruto"),
    (amounts(case(status=None)), "status PTKP"),
])
def test_missing_information_is_asked(query, word):
    result = ask(query)
    assert result.status == "clarify" and word in result.message


@pytest.mark.parametrize("query", [
    Query(in_scope=False, needs_amount=True, needs_rules=False, cases=[]),
    rules(case(2021, 12)),
    rules(case(2027, 1)),
    amounts(case(status="X/1")),
    amounts(case(2024, 12, withheld=150_000)),
])
def test_unsupported_question_gets_no_answer(query):
    result = ask(query, Statement(period="2024-01", text="Tebakan.", clauses=["pp-58-2023/2"]))
    assert result.status == "not_found" and result.message and not result.parts


@pytest.mark.parametrize("withheld", [200_000, 2_200_000])  # per bulan, atau total 11 bulan
def test_matching_earlier_deductions_are_accepted(withheld):
    assert ask(amounts(case(2024, 12, withheld=withheld))).parts[0].amount == 515_000


@pytest.mark.parametrize("statement", [
    Statement(period="2023-11", text="Pakai tarif efektif.", clauses=["pp-58-2023/2"]),
    Statement(period="2023-11", text="Pajaknya dibagi 12.", clauses=[]),
    Statement(period="2023-11", text="Batasnya Rp7.000.000.", clauses=["pmk-250-2008/1"]),
])
def test_unsupported_statement_is_removed(statement):
    good = Statement(period="2023-11", text="Batasnya Rp500.000 sebulan.", clauses=["pmk-250-2008/1"])
    result = ask(rules(case(2023, 11)), statement, good)
    assert [p.text for p in result.parts] == [good.text]
    assert result.unanswered


def test_ptkp_is_computed_by_code():
    model = FakeModel(rules(case(2023, 7, status="K/2")),
                      Statement(period="2023-07", text="PTKP Rp67.500.000.", clauses=["pmk-101-2016/1"]))
    result = answer("PTKP K/2?", model, lambda text, period: valid_clauses(period), TODAY)
    assert any("Rp67.500.000" in fact for fact in model.facts)
    assert result.parts[0].text == "PTKP Rp67.500.000."


def test_rules_and_amounts_use_their_own_periods():
    periods = []
    model = FakeModel(
        Query(in_scope=True, needs_amount=True, needs_rules=True, cases=[case(2023, 11), case(2024, 1)]),
        Statement(period="2024-01", text="Potong Rp226.250.", clauses=["pp-58-2023/2"]),
    )

    def search(question, period):
        periods.append(period)
        return [c for c in valid_clauses(period) if c.id in {"pmk-252-2008/13", "pp-58-2023/2"}]

    result = answer("Bandingkan kedua masa.", model, search, TODAY)
    assert periods == [date(2023, 11, 1), date(2024, 1, 1)]
    assert [p.amount for p in result.parts] == [226_250, 200_000]
    assert result.unanswered


def test_invented_rupiah_is_not_supported_by_an_uncited_article(caplog):
    query = rules(case(2023, 11))
    statement = Statement(period="2023-11", text="Batasnya Rp500.000.", clauses=["pmk-252-2008/13"])
    result = ask(query, statement)
    assert result.status == "not_found" and result.unanswered
    assert len(caplog.records) == 1


def test_missing_search_results_are_reported_per_period():
    model = FakeModel(rules(case(2023, 11), case(2024, 1)),
                      Statement(period="2023-11", text="Gunakan biaya jabatan.", clauses=["pmk-250-2008/1"]))
    def search(question, period):
        return [] if period.year == 2024 else [c for c in valid_clauses(period) if c.id == "pmk-250-2008/1"]
    result = answer("Bandingkan aturan.", model, search, TODAY)
    assert result.status == "answered"
    assert any("2024-01" in message for message in result.unanswered)


@pytest.mark.parametrize("month", [0, 13])
def test_invalid_month_is_not_supported(month):
    assert ask(rules(case(month=month))).status == "not_found"


def test_unfiltered_search_cannot_authorize_a_superseded_article():
    stale = next(c for c in valid_clauses(date(2023, 1, 1)) if c.id == "pmk-250-2008/1")
    model = FakeModel(rules(case(2024, 1)),
                      Statement(period="2024-01", text="Pakai biaya jabatan.", clauses=[stale.id]))
    result = answer("Aturan Januari 2024?", model, lambda *_: [stale], TODAY)
    assert result.status == "not_found" and not result.parts


def test_unanswered_does_not_repeat_an_invented_amount():
    model = FakeModel(rules(case(2024, 1)))
    model.draft.unanswered = ["Potongan yang belum dipastikan adalah Rp999.888."]
    result = answer("Aturan Januari 2024?", model, lambda *_: [], TODAY)
    assert result.unanswered and "999.888" not in result.model_dump_json()


@pytest.mark.parametrize("withheld,basis,expected", [
    (200_000, "total", "not_found"), (2_200_000, "monthly", "not_found"),
    (200_000, "monthly", "answered"), (2_200_000, "total", "answered"),
])
def test_explicit_basis_of_prior_withholding(withheld, basis, expected):
    december = case(2024, 12, withheld=withheld)
    december = Case(**december.model_dump(exclude={"withheld_basis"}), withheld_basis=basis)
    assert ask(amounts(december)).status == expected


@pytest.mark.parametrize("text", ["Pada November 2023 gunakan tarif efektif.", "Untuk masa pajak 2023-11, gunakan tarif efektif."])
def test_statement_about_another_period_is_not_accepted(text):
    wrong = Statement(period="2024-01", text=text, clauses=["pp-58-2023/2"])
    assert not ask(rules(case(2023, 11), case(2024, 1)), wrong).parts


@pytest.mark.parametrize("text", ["Batasnya IDR 7.123.456.", "Batasnya Rp-7.123.456."])
def test_other_currency_notation_is_checked(text):
    wrong = Statement(period="2023-11", text=text, clauses=["pmk-250-2008/1"])
    assert not ask(rules(case(2023, 11)), wrong).parts


def test_complete_out_of_scope_date_does_not_request_payroll_data():
    assert ask(amounts(case(2021, 12, gross=None))).status == "not_found"


@pytest.mark.parametrize("amount", ["7.000.000", "7000000", "7jt", "7 jt", "700rb"])
def test_invented_amount_without_rp_is_removed(amount):
    wrong = Statement(period="2023-11", text=f"Batasnya {amount} sebulan.", clauses=["pmk-250-2008/1"])
    assert not ask(rules(case(2023, 11)), wrong).parts


@pytest.mark.parametrize("question, text", [
    ("Gaji 10jt, berapa biaya jabatannya?", "Gaji Rp10.000.000 dikurangi biaya jabatan."),
    ("Pertanyaan", "Batasnya Rp500.000-Rp6.000.000."),
])
def test_supported_amount_notation_is_kept(question, text):
    right = Statement(period="2023-11", text=text, clauses=["pmk-250-2008/1"])
    assert ask(rules(case(2023, 11)), right, question=question).parts


@pytest.mark.parametrize("period, text, clause", [
    ((2024, 12), "Kurangi pajak setahun dengan potongan untuk Januari 2024 sampai November 2024.", "pmk-168-2023/15"),
    ((2025, 12), "Kembalikan selisihnya paling lambat pada Januari 2026.", "pmk-168-2023/21"),
])
def test_statement_may_mention_another_month_under_the_same_rule(period, text, clause):
    right = Statement(period="%d-%02d" % period, text=text, clauses=[clause])
    assert ask(rules(case(*period)), right).parts


def test_article_cannot_support_a_month_before_it_applied():
    wrong = Statement(period="2024-01", text="Gunakan tarif efektif untuk November 2023.", clauses=["pp-58-2023/2"])
    assert not ask(rules(case(2024, 1)), wrong).parts


def test_two_employees_in_one_month_are_asked_separately():
    result = ask(amounts(case(status="K/0"), case(status="K/1")))
    assert result.status == "clarify" and "satu per satu" in result.message


@pytest.mark.parametrize("month, expected", [(12, "adalah masa pajak terakhir"), (11, "bukan masa pajak terakhir")])
def test_model_is_told_which_month_is_the_last_tax_period(month, expected):
    model = FakeModel(rules(case(2023, month)))
    answer("Pertanyaan", model, lambda text, period: valid_clauses(period), TODAY)
    assert any(expected in fact for fact in model.facts)


def test_ptkp_amount_can_cite_its_source_even_if_search_misses_it():
    statement = Statement(period="2023-07", text="PTKP K/2 setahun Rp67.500.000.", clauses=["pmk-101-2016/1"])
    model = FakeModel(rules(case(2023, 7, status="K/2")), statement)
    result = answer("Pertanyaan", model, lambda text, period: [], TODAY)
    assert [part.clauses for part in result.parts] == [["pmk-101-2016/1"]]


@pytest.mark.parametrize("year, month, stated", [(2024, 1, True), (2025, 11, True), (2024, 12, False), (2023, 11, False)])
def test_model_is_told_when_tax_applies_to_gross_pay(year, month, stated):
    model = FakeModel(rules(case(year, month)))
    answer("Pertanyaan", model, lambda text, period: valid_clauses(period), TODAY)
    assert any("penghasilan bruto tanpa pengurang" in fact for fact in model.facts) is stated


def test_gross_pay_rule_can_cite_its_source_even_if_search_misses_it():
    statement = Statement(
        period="2025-03", text="Zakat tidak mengurangi potongan bulan ini.", clauses=["pmk-168-2023/8", "pmk-168-2023/15"],
    )
    model = FakeModel(rules(case(2025, 3, status=None)), statement)
    result = answer("Pertanyaan", model, lambda text, period: [], TODAY)
    assert [part.clauses for part in result.parts] == [["pmk-168-2023/8", "pmk-168-2023/15"]]


def test_pension_is_not_asked_when_the_month_uses_the_effective_rate():
    result = ask(amounts(case(2024, 3, 12_000_000, pension=None, status="K/1")))
    assert result.status == "answered"
    assert result.parts[0].amount == 360_000  # Kategori B, 3%


def test_amount_carries_its_worksheet():
    part = ask(amounts(case(2023, 11))).parts[0]
    assert part.steps[-1].value == "Rp226.250"
    assert {step.clause for step in part.steps} <= set(part.clauses)


def test_answer_reports_what_was_read_from_the_question():
    query = amounts(case(2024, 3, gross=None, pension=None, status="K/1"))
    result = ask(query)
    assert result.status == "clarify"
    assert result.cases == query.cases
    assert result.missing == ["gross"]


def test_out_of_scope_answer_reports_nothing_read():
    result = ask(Query(in_scope=False, needs_amount=False, needs_rules=False, cases=[case()]))
    assert result.cases == [] and result.missing == []


def test_at_most_three_search_queries_follow_the_question():
    query = rules(case()).model_copy(update={"search_queries": ["a", "b", "c", "d"]})
    seen = []

    def search(texts, period):
        seen.append(texts)
        return valid_clauses(period)

    answer("Pertanyaan", FakeModel(query), search, TODAY)
    assert seen == [["Pertanyaan", "a", "b", "c"]]


def test_more_than_three_dependants_are_counted_as_three():
    capped = ask(amounts(case(2024, 9, 12_000_000, status="K/4")))
    assert [p.amount for p in capped.parts if p.amount is not None] == [
        p.amount for p in ask(amounts(case(2024, 9, 12_000_000, status="K/3"))).parts
    ]
    note = capped.parts[0]
    assert note.amount is None and "paling banyak 3" in note.text and "K/3" in note.text
    assert note.clauses == ["pmk-101-2016/1"]


def test_ptkp_rule_answer_uses_three_dependants():
    model = FakeModel(rules(case(2023, 7, status="TK/5")))
    result = answer("PTKP pegawai lajang dengan lima tanggungan?", model, lambda *_: [], TODAY)
    assert any("PTKP TK/3 setahun Rp67.500.000" in fact for fact in model.facts)
    assert any("paling banyak 3" in fact for fact in model.facts)
    assert any("paling banyak 3" in part.text for part in result.parts)


@pytest.mark.parametrize("query", [amounts(case(status="K/x")), rules(case(status="kawin"))])
def test_invalid_status_is_rejected_in_plain_words(query):
    result = ask(query)
    assert result.status == "not_found" and not result.parts
    assert "TK/0" in result.message and "'" not in result.message
