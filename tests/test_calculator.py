from datetime import date

import pytest

from pph21.calculator import monthly_tax
from pph21.clauses import valid_clauses


@pytest.mark.parametrize("gross, pension, status, period, amount", [
    (10_000_000, 100_000, "K/0", date(2023, 11, 1), 226_250),
    (10_000_000, 100_000, "K/0", date(2024, 1, 1), 200_000),
    (10_000_000, 100_000, "K/0", date(2024, 12, 1), 515_000),
    (7_777_000, 0, "TK/0", date(2023, 11, 1), 144_404),
    (7_777_000, 0, "TK/0", date(2023, 12, 1), 144_406),  # Sisa pembulatan masuk Desember
    (4_500_000, 0, "TK/0", date(2023, 11, 1), 0),
    (4_500_000, 0, "TK/0", date(2024, 12, 1), 0),
    (17_000_000, 0, "K/0", date(2024, 12, 1), -35_000),  # Kelebihan potong dikembalikan
])
def test_monthly_tax(gross, pension, status, period, amount):
    assert monthly_tax(gross, pension, status, period).amount == amount


def test_cites_the_rule_for_the_period():
    old = monthly_tax(10_000_000, 0, "K/0", date(2023, 12, 1))
    new = monthly_tax(10_000_000, 0, "K/0", date(2024, 1, 1))
    assert "pmk-252-2008/13" in old.clauses
    assert new.clauses == ("pmk-168-2023/15", "pp-58-2023/2")


@pytest.mark.parametrize("period, basis", [
    (date(2023, 11, 1), {
        "pmk-252-2008/10", "pmk-252-2008/13", "pmk-250-2008/1", "pmk-101-2016/1", "uu-7-2021/17",
    }),
    (date(2024, 12, 1), {
        "pmk-168-2023/8", "pmk-168-2023/10", "pmk-168-2023/15", "pp-58-2023/2",
        "pmk-101-2016/1", "uu-7-2021/17",
    }),
])
def test_cites_every_rule_behind_the_annual_tax(period, basis):
    assert set(monthly_tax(10_000_000, 100_000, "K/0", period).clauses) == basis


def test_rejects_periods_before_2022():
    with pytest.raises(ValueError):
        monthly_tax(10_000_000, 0, "K/0", date(2021, 12, 1))


@pytest.mark.parametrize("period", [date(2023, 11, 1), date(2024, 1, 1), date(2024, 12, 1)])
def test_calculator_citations_are_in_force(period):
    valid_ids = {clause.id for clause in valid_clauses(period)}
    tax = monthly_tax(10_000_000, 100_000, "K/0", period)
    assert tax.clauses and set(tax.clauses) <= valid_ids
    if period == date(2024, 12, 1):
        assert "pmk-168-2023/10" in tax.clauses


@pytest.mark.parametrize("gross,pension", [(-1, 0), (0, -1), (10_000_000.5, 0), (1, True)])
def test_requires_nonnegative_whole_rupiah(gross, pension):
    with pytest.raises(ValueError):
        monthly_tax(gross, pension, "K/0", date(2024, 2, 1))


def rows(tax):
    return [(step.label, step.value, step.clause) for step in tax.steps]


def test_shows_each_step_of_the_annual_method():
    tax = monthly_tax(10_000_000, 100_000, "K/0", date(2023, 11, 1))
    assert rows(tax) == [
        ("Gaji setahun", "120.000.000", "pmk-252-2008/13"),
        ("Biaya jabatan 5%, paling banyak 6.000.000", "−6.000.000", "pmk-250-2008/1"),
        ("Iuran pensiun setahun", "−1.200.000", "pmk-252-2008/10"),
        ("PTKP K/0", "−58.500.000", "pmk-101-2016/1"),
        ("Penghasilan kena pajak, dibulatkan ke bawah ke ribuan", "54.300.000", "pmk-252-2008/10"),
        ("PPh setahun", "2.715.000", "uu-7-2021/17"),
        ("Potong bulan ini", "Rp226.250", "pmk-252-2008/13"),
    ]
    assert tax.steps[-1].note == "2.715.000 ÷ 12"
    assert [step.kind for step in tax.steps][-3:] == ["subtotal", "line", "total"]


def test_shows_each_step_of_the_monthly_effective_rate():
    tax = monthly_tax(9_600_000, 0, "K/0", date(2024, 1, 1))
    assert rows(tax) == [
        ("Gaji bruto sebulan", "9.600.000", "pmk-168-2023/15"),
        ("Kategori tarif efektif untuk K/0", "A", "pp-58-2023/2"),
        ("Tarif efektif bulanan", "1,75%", "pp-58-2023/2"),
        ("Potong bulan ini", "Rp168.000", "pmk-168-2023/15"),
    ]
    assert tax.steps[-1].note == "9.600.000 × 1,75%"


def test_december_subtracts_what_was_already_withheld():
    tax = monthly_tax(17_000_000, 0, "K/0", date(2024, 12, 1))
    labels = [step.label for step in tax.steps]
    assert labels[0] == "Gaji setahun" and labels[-2:] == ["Sudah dipotong Januari–November", "Kembalikan di Desember"]
    assert tax.steps[-2].value == "−14.960.000" and tax.steps[-2].note == "11 × 1.360.000"
    assert tax.steps[-1].value == "Rp35.000"
    assert tax.steps[0].clause == "pmk-168-2023/8"


def test_fractional_job_expense_is_shown_exactly():
    tax = monthly_tax(3_333_333, 0, "TK/0", date(2023, 11, 1))
    assert tax.steps[1].value == "−1.999.999,8"


@pytest.mark.parametrize("period", [date(2023, 11, 1), date(2023, 12, 1), date(2024, 1, 1), date(2024, 12, 1)])
def test_every_step_cites_a_clause_of_the_answer(period):
    tax = monthly_tax(10_000_000, 100_000, "K/0", period)
    assert {step.clause for step in tax.steps} <= set(tax.clauses)
