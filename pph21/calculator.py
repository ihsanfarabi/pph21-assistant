"""Monthly PPh 21 for a permanent employee with constant pay for a full year."""

from dataclasses import dataclass
from datetime import date
from typing import Literal

from .tables import annual_tax, category, ptkp, ter_rate

# PTKP and the progressive rates, used for every annual calculation.
_ANNUAL_CLAUSES = ("pmk-101-2016/1", "uu-7-2021/17")


@dataclass(frozen=True)
class Step:
    """One line of the worksheet a payroll officer can check by hand."""

    label: str
    value: str
    clause: str
    note: str = ""
    kind: Literal["line", "subtotal", "total"] = "line"


@dataclass(frozen=True)
class Tax:
    amount: int
    clauses: tuple[str, ...]
    steps: tuple[Step, ...] = ()


def _number(hundredths: int) -> str:
    """Indonesian notation for a value given in hundredths: 199999980 becomes 1.999.999,8."""
    whole, cents = divmod(abs(hundredths), 100)
    text = f"{whole:,}".replace(",", ".")
    if cents:
        text += "," + f"{cents:02d}".rstrip("0")
    return ("−" if hundredths < 0 else "") + text


def _rupiah(amount: int) -> str:
    return _number(amount * 100)


def _percent(basis_points: int) -> str:
    return _number(basis_points) + "%"


def _yearly_steps(
    gross: int, pension: int, status: str, clauses: tuple[str, str, str, str],
) -> tuple[int, list[Step]]:
    """Annual tax and its worksheet. clauses cite gross pay, job expense, pension and taxable income."""
    gross_clause, expense_clause, pension_clause, taxable_clause = clauses
    annual_gross = gross * 12
    # Keep the 5% deduction exact until taxable income is rounded to Rp1,000.
    expense_times_100 = min(annual_gross * 5, 6_000_000 * 100)
    taxable_times_100 = (annual_gross - pension * 12 - ptkp(status)) * 100 - expense_times_100
    taxable = max(0, taxable_times_100 // 100_000) * 1_000
    tax = annual_tax(taxable)
    steps = [
        Step("Gaji setahun", _rupiah(annual_gross), gross_clause, note=f"{_rupiah(gross)} × 12"),
        Step("Biaya jabatan 5%, paling banyak 6.000.000", _number(-expense_times_100), expense_clause),
        Step("Iuran pensiun setahun", _rupiah(-pension * 12), pension_clause),
        Step(f"PTKP {status}", _rupiah(-ptkp(status)), "pmk-101-2016/1"),
        Step("Penghasilan kena pajak, dibulatkan ke bawah ke ribuan", _rupiah(taxable), taxable_clause, kind="subtotal"),
        Step("PPh setahun", _rupiah(tax), "uu-7-2021/17"),
    ]
    return tax, steps


def _total(amount: int, december: bool, clause: str, note: str) -> Step:
    label = ("Kembalikan di Desember" if amount < 0 else "Potong Desember") if december else "Potong bulan ini"
    return Step(label, "Rp" + _rupiah(abs(amount)), clause, note=note, kind="total")


def monthly_tax(gross: int, pension: int, status: str, period: date) -> Tax:
    """Return withholding in rupiah. A negative December amount is a refund."""
    if period < date(2022, 1, 1):
        raise ValueError("Masa pajak harus mulai Januari 2022.")
    if type(gross) is not int or gross < 0 or type(pension) is not int or pension < 0:
        raise ValueError("Gaji dan iuran pensiun harus berupa rupiah bulat nonnegatif.")

    december = period.month == 12
    if period.year < 2024:
        annual, steps = _yearly_steps(
            gross, pension, status, ("pmk-252-2008/13", "pmk-250-2008/1", "pmk-252-2008/10", "pmk-252-2008/10"))
        # Project convention: round down each advance and settle the remainder in December.
        advance = annual // 12
        if december:
            amount = annual - advance * 11
            steps.append(Step("Sudah dipotong Januari–November", _rupiah(-advance * 11), "pmk-252-2008/13",
                              note=f"11 × {_rupiah(advance)}"))
            steps.append(_total(amount, True, "pmk-252-2008/13", f"{_rupiah(annual)} − {_rupiah(advance * 11)}"))
        else:
            amount = advance
            steps.append(_total(amount, False, "pmk-252-2008/13", f"{_rupiah(annual)} ÷ 12"))
        clauses = ("pmk-252-2008/10", "pmk-252-2008/13", "pmk-250-2008/1") + _ANNUAL_CLAUSES
        return Tax(amount, clauses, tuple(steps))

    rate = ter_rate(gross, status)
    advance = gross * rate // 10_000
    clauses = ("pmk-168-2023/15", "pp-58-2023/2")
    if december:
        clauses += ("pmk-168-2023/8", "pmk-168-2023/10") + _ANNUAL_CLAUSES
        annual, steps = _yearly_steps(
            gross, pension, status, ("pmk-168-2023/8", "pmk-168-2023/10", "pmk-168-2023/10", "pmk-168-2023/8"))
        amount = annual - advance * 11
        steps.append(Step("Sudah dipotong Januari–November", _rupiah(-advance * 11), "pmk-168-2023/15",
                          note=f"11 × {_rupiah(advance)}"))
        steps.append(_total(amount, True, "pmk-168-2023/15", f"{_rupiah(annual)} − {_rupiah(advance * 11)}"))
        return Tax(amount, clauses, tuple(steps))
    steps = (
        Step("Gaji bruto sebulan", _rupiah(gross), "pmk-168-2023/15"),
        Step(f"Kategori tarif efektif untuk {status}", category(status), "pp-58-2023/2"),
        Step("Tarif efektif bulanan", _percent(rate), "pp-58-2023/2"),
        _total(advance, False, "pmk-168-2023/15", f"{_rupiah(gross)} × {_percent(rate)}"),
    )
    return Tax(advance, clauses, steps)
