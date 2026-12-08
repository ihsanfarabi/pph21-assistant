"""Rate tables for an Indonesian resident employee with an NPWP."""

import json
import re
from pathlib import Path

# PP 58/2023, Pasal 2 and Lampiran A–C.
_TER = json.loads((Path(__file__).parent / "data" / "ter.json").read_text(encoding="utf-8"))
_CATEGORIES = {
    "TK/0": "A", "TK/1": "A", "K/0": "A",
    "TK/2": "B", "TK/3": "B", "K/1": "B", "K/2": "B",
    "K/3": "C",
}

# UU PPh, Pasal 17 ayat (1) huruf a, as amended by UU 7/2021.
_ANNUAL_BRACKETS = (
    (60_000_000, 5),
    (250_000_000, 15),
    (500_000_000, 25),
    (5_000_000_000, 30),
)


def category(status: str) -> str:
    """Effective-rate category A, B or C for a PTKP status."""
    try:
        return _CATEGORIES[status]
    except KeyError:
        raise ValueError(f"Status PTKP tidak dikenal: {status!r}") from None


def ptkp_status(status: str) -> str:
    """Status with dependants capped at three, the most PMK 101/2016 Pasal 1 allows per family."""
    match = re.fullmatch(r"(TK|K)/(\d+)", status)
    if match is None:
        raise ValueError("Status PTKP tidak sah. Tulis TK atau K diikuti jumlah tanggungan, misalnya TK/0 atau K/2.")
    return f"{match[1]}/{min(int(match[2]), 3)}"


def ptkp(status: str) -> int:
    """Annual non-taxable income (rupiah), under PMK 101/2016 Pasal 1."""
    category(status)
    marriage, dependents = status.split("/")
    marriage_allowance = 4_500_000 if marriage == "K" else 0
    return 54_000_000 + marriage_allowance + 4_500_000 * int(dependents)


def ter_rate(gross: int, status: str) -> int:
    """Monthly effective rate in basis points, using an inclusive upper limit."""
    if type(gross) is not int or gross < 0:
        raise ValueError("Penghasilan bruto harus berupa rupiah bulat nonnegatif.")
    for upper, rate in _TER[category(status)]:
        if upper is None or gross <= upper:
            return rate
    raise RuntimeError("Tabel TER tidak memiliki lapisan terakhir.")


def annual_tax(taxable: int) -> int:
    """Tax on annual taxable income already rounded down to thousands of rupiah."""
    if type(taxable) is not int or taxable < 0:
        raise ValueError("Penghasilan kena pajak harus berupa rupiah bulat nonnegatif.")
    total = 0
    lower = 0
    for upper, percent in _ANNUAL_BRACKETS:
        total += (min(upper, taxable) - lower) * percent
        if taxable <= upper:
            return total // 100
        lower = upper
    return (total + (taxable - lower) * 35) // 100
