import json
from pathlib import Path

import pytest

from pph21.tables import annual_tax, ptkp, ter_rate

TER = json.loads((Path(__file__).resolve().parents[1] / "pph21/data/ter.json").read_text())


# Jumlah lapisan, total batas atas, dan total tarif dari Lampiran PP 58/2023.
@pytest.mark.parametrize("category, rows, upper_sum, rate_sum", [
    ("A", 44, 5_836_750_000, 60_925),
    ("B", 40, 5_975_750_000, 60_050),
    ("C", 41, 6_093_950_000, 60_100),
])
def test_ter_matches_regulation(category, rows, upper_sum, rate_sum):
    table = TER[category]
    uppers = [upper for upper, _ in table[:-1]]
    assert len(table) == rows
    assert uppers == sorted(uppers) and table[-1][0] is None
    assert sum(uppers) == upper_sum
    assert sum(rate for _, rate in table) == rate_sum


@pytest.mark.parametrize("gross, status, rate", [
    (15_500_000, "TK/0", 700),   # Contoh Tuan B, PMK 168/2023
    (30_080_000, "K/0", 1300),   # Contoh Tuan A, PMK 168/2023
    (50_080_000, "K/0", 1800),
    (5_400_000, "TK/0", 0),      # Tepat di batas
    (5_400_001, "TK/0", 25),
    (29_350_001, "K/1", 1200),
    (6_600_001, "K/3", 25),
])
def test_ter_rate(gross, status, rate):
    assert ter_rate(gross, status) == rate


def test_ptkp():
    assert [ptkp(s) for s in ("TK/0", "K/0", "K/3")] == [54_000_000, 58_500_000, 72_000_000]


def test_unknown_status_is_rejected():
    with pytest.raises(ValueError):
        ptkp("K/4")
    with pytest.raises(ValueError):
        ter_rate(10_000_000, "K/4")


def test_annual_tax():
    assert annual_tax(54_300_000) == 2_715_000    # Contoh Tuan R, PP 58/2023
    assert annual_tax(382_860_000) == 64_715_000  # Contoh Tuan A, PMK 168/2023


@pytest.mark.parametrize("taxable, expected", [
    (0, 0),
    (60_000_000, 3_000_000),
    (250_000_000, 31_500_000),
    (500_000_000, 94_000_000),
    (5_000_000_000, 1_444_000_000),
    (5_000_001_000, 1_444_000_350),
])
def test_annual_brackets(taxable, expected):
    assert annual_tax(taxable) == expected


@pytest.mark.parametrize("status, allowance, category", [
    ("TK/0", 54_000_000, "A"),
    ("TK/1", 58_500_000, "A"),
    ("TK/2", 63_000_000, "B"),
    ("TK/3", 67_500_000, "B"),
    ("K/0", 58_500_000, "A"),
    ("K/1", 63_000_000, "B"),
    ("K/2", 67_500_000, "B"),
    ("K/3", 72_000_000, "C"),
])
def test_allowance_and_bracket_boundaries(status, allowance, category):
    assert ptkp(status) == allowance
    bounds = TER[category]
    assert ter_rate(0, status) == 0
    for (upper, rate), (_, next_rate) in zip(bounds, bounds[1:]):
        assert ter_rate(upper, status) == rate
        assert ter_rate(upper + 1, status) == next_rate
