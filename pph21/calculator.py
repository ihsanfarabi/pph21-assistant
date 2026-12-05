"""Monthly PPh 21 for a permanent employee with constant pay for a full year."""

from dataclasses import dataclass
from datetime import date

from .tables import annual_tax, ptkp, ter_rate

# PTKP and the progressive rates, used for every annual calculation.
_ANNUAL_CLAUSES = ("pmk-101-2016/1", "uu-7-2021/17")


@dataclass(frozen=True)
class Tax:
    amount: int
    clauses: tuple[str, ...]


def _yearly_tax(gross: int, pension: int, status: str) -> int:
    annual_gross = gross * 12
    # Keep the 5% deduction exact until taxable income is rounded to Rp1,000.
    expense_times_100 = min(annual_gross * 5, 6_000_000 * 100)
    taxable_times_100 = (annual_gross - pension * 12 - ptkp(status)) * 100 - expense_times_100
    taxable = max(0, taxable_times_100 // 100_000) * 1_000
    return annual_tax(taxable)


def monthly_tax(gross: int, pension: int, status: str, period: date) -> Tax:
    """Return withholding in rupiah. A negative December amount is a refund."""
    if period < date(2022, 1, 1):
        raise ValueError("Masa pajak harus mulai Januari 2022.")
    if type(gross) is not int or gross < 0 or type(pension) is not int or pension < 0:
        raise ValueError("Gaji dan iuran pensiun harus berupa rupiah bulat nonnegatif.")

    if period.year < 2024:
        annual = _yearly_tax(gross, pension, status)
        # Project convention: round down each advance and settle the remainder in December.
        advance = annual // 12
        amount = annual - advance * 11 if period.month == 12 else advance
        return Tax(amount, ("pmk-252-2008/10", "pmk-252-2008/13", "pmk-250-2008/1") + _ANNUAL_CLAUSES)

    advance = gross * ter_rate(gross, status) // 10_000
    clauses = ("pmk-168-2023/15", "pp-58-2023/2")
    if period.month == 12:
        clauses += ("pmk-168-2023/8", "pmk-168-2023/10") + _ANNUAL_CLAUSES
        return Tax(_yearly_tax(gross, pension, status) - advance * 11, clauses)
    return Tax(advance, clauses)
