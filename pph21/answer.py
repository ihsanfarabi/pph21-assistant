"""Answer a payroll question with period-specific evidence and calculator results."""

import logging
import re
from collections.abc import Callable
from datetime import date
from decimal import Decimal
from typing import Literal, Protocol

from pydantic import BaseModel, Field

from .calculator import Step, monthly_tax
from .clauses import Clause, valid_clauses
from .tables import ptkp, ptkp_status

logger = logging.getLogger(__name__)


class Case(BaseModel):
    year: int | None
    month: int | None
    gross: int | None
    pension: int | None
    status: str | None
    withheld: int | None
    withheld_basis: Literal["monthly", "total"] | None = Field(
        default=None, description="Basis potongan Januari–November jika disebutkan: per bulan atau total."
    )


class PayrollQuery(BaseModel):
    in_scope: bool
    needs_amount: bool
    needs_rules: bool
    cases: list[Case]


class Query(PayrollQuery):
    search_queries: list[str] = Field(default_factory=list, description="1–3 frasa konsep pajak untuk mencari pasal.")


class Statement(BaseModel):
    period: str
    text: str
    clauses: list[str]


class Draft(BaseModel):
    statements: list[Statement]
    unanswered: list[str]


class Part(Statement):
    amount: int | None = None
    steps: list[Step] = Field(default_factory=list)


class Answer(BaseModel):
    status: Literal["answered", "clarify", "not_found"]
    message: str = ""
    parts: list[Part] = Field(default_factory=list)
    unanswered: list[str] = Field(default_factory=list)
    cases: list[Case] = Field(default_factory=list, description="Data read from the question, to show it back.")
    missing: list[str] = Field(default_factory=list, description="Case fields the question still has to give.")


Search = Callable[[list[str], date | None], list[Clause]]


class Model(Protocol):
    def parse(self, question: str, today: date) -> Query: ...
    def write(self, question: str, hits: dict[str, list[Clause]], facts: list[str]) -> Draft: ...


def _needs(case: Case, field: str) -> bool:
    """Pension matters only where the annual method applies: before 2024 and every December."""
    if field != "pension" or case.year is None or case.month is None:
        return True
    return not _taxes_gross_pay(date(case.year, case.month, 1))


def _missing(query: Query) -> list[tuple[str, str]]:
    if not query.cases:
        return [("period", "bulan dan tahun")]
    fields = [("month", "bulan"), ("year", "tahun")]
    if query.needs_amount:
        fields.extend([("gross", "gaji bruto"), ("pension", "iuran pensiun"), ("status", "status PTKP")])
    return [
        (field, label) for field, label in fields
        if any(getattr(c, field) is None and _needs(c, field) for c in query.cases)
    ]


def _rupiah(amount: int) -> str:
    return "Rp" + f"{amount:,}".replace(",", ".")


def _withholding(case: Case, period: date, label: str) -> Part:
    if period.month == 12 and case.withheld is not None:
        november = monthly_tax(case.gross, case.pension, case.status, period.replace(month=11))
        expected = {"monthly": november.amount, "total": 11 * november.amount}
        allowed = expected.values() if case.withheld_basis is None else (expected[case.withheld_basis],)
        if case.withheld not in allowed:
            raise ValueError("Potongan Januari–November berbeda dari hasil kalkulator. Potongan Desember belum dapat ditentukan.")
    # Months on the effective rate ignore pension, so the question may leave it out.
    pension = 0 if case.pension is None else case.pension
    tax = monthly_tax(case.gross, pension, case.status, period)
    action = "Kembalikan" if tax.amount < 0 else "Potong"
    return Part(period=label, text=f"{action} {_rupiah(abs(tax.amount))}.",
                clauses=list(tax.clauses), amount=tax.amount, steps=list(tax.steps))


# Recognize official notation (Rp.500.000,00), payroll shorthand (10 juta, 10jt),
# and bare amounts (7.000.000). A hyphen after a number is a range, not a minus sign.
_MONEY = re.compile(
    r"(?:(?P<before>(?<!\w)[-−])?(?P<prefix>(?:Rp\.?|IDR)\s*)|(?<![\w.,]))(?P<after>[-−])?"
    r"(?P<number>\d+(?:\.\d+)*(?:,\d+)?)"
    r"(?:\s*(?P<unit>ribu|rb|juta|jt|miliar|triliun|rupiah)\b)?", re.IGNORECASE,
)
_BARE_AMOUNT = re.compile(r"\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d{5,}")
_SCALE = {
    "ribu": 1_000, "rb": 1_000, "juta": 1_000_000, "jt": 1_000_000,
    "miliar": 1_000_000_000, "triliun": 1_000_000_000_000,
}


def _money_values(text: str) -> set[Decimal]:
    values = set()
    for match in _MONEY.finditer(text):
        if match["prefix"] or match["unit"] or _BARE_AMOUNT.fullmatch(match["number"]):
            number = Decimal(match["number"].replace(".", "").replace(",", "."))
            unit = (match["unit"] or "").lower()
            sign = -1 if match["before"] or match["after"] else 1
            values.add(sign * number * _SCALE.get(unit, 1))
    return values


_MONTHS = "januari februari maret april mei juni juli agustus september oktober november desember".split()
_TOPIC_PERIOD = re.compile(
    r"(?:^|\b(?:pada|untuk|masa pajak)\s+)(?:(?:masa pajak|bulan)\s+)?"
    rf"(?:(?P<month>{'|'.join(_MONTHS)})\s+(?P<year>[12]\d{{3}})|(?P<iso>[12]\d{{3}}-(?:0[1-9]|1[0-2])))\b",
    re.IGNORECASE,
)


def _topic_periods(text: str) -> list[date]:
    return [
        date.fromisoformat(match["iso"] + "-01") if match["iso"]
        else date(int(match["year"]), _MONTHS.index(match["month"].lower()) + 1, 1)
        for match in _TOPIC_PERIOD.finditer(text)
    ]


def _in_force(clause: Clause, period: date) -> bool:
    return clause.valid_from <= period and (clause.valid_to is None or period < clause.valid_to)


def _supported(statement: Statement, hits: list[Clause], known: set[Decimal]) -> bool:
    articles = {hit.id: hit for hit in hits}
    if not statement.text.strip() or not statement.clauses:
        return False
    if not set(statement.clauses) <= articles.keys():
        return False
    # A sentence may mention another month only if the cited articles also apply then.
    mentioned = _topic_periods(statement.text)
    if not all(_in_force(articles[clause_id], period) for clause_id in statement.clauses for period in mentioned):
        return False
    amounts = _money_values(statement.text)
    for clause_id in statement.clauses:
        known = known | _money_values(articles[clause_id].text)
    return amounts <= known


def _taxes_gross_pay(period: date) -> bool:
    """Since 2024, every month except December applies the monthly effective rate to gross pay."""
    return period.year >= 2024 and period.month != 12


def _fact_sources(period: date, case: Case) -> set[str]:
    """Articles behind the facts in answer(). They must be citable even if search misses them."""
    sources = set()
    if case.status is not None:
        sources.add("pmk-101-2016/1")
    if _taxes_gross_pay(period):
        sources |= {"pmk-168-2023/8", "pmk-168-2023/15", "pp-58-2023/2"}
    return sources


def _explain(
    question: str, search_queries: list[str], model: Model, search: Search,
    periods: dict[date, Case], facts: dict[str, list[str]],
) -> tuple[list[Part], list[str]]:
    hits = {}
    for period, case in periods.items():
        found = search([question, *search_queries[:3]], period)
        sources = _fact_sources(period, case)
        hits[period.strftime("%Y-%m")] = found + [
            clause for clause in valid_clauses(period) if clause.id in sources and clause not in found
        ]
    draft = model.write(question, hits, [fact for group in facts.values() for fact in group])
    question_amounts = _money_values(question)
    parts = []
    unanswered = []
    for message in draft.unanswered:
        if _money_values(message) <= question_amounts:
            unanswered.append(message)
        else:
            logger.warning("Nominal dalam bagian yang belum terjawab tidak didukung.")
            unanswered.append("Sebagian pertanyaan belum dapat dijawab dari sumber yang tersedia.")

    # Even an unfiltered search result must be in force to serve as a citation.
    citable = {}
    for period in periods:
        label = period.strftime("%Y-%m")
        citable[label] = [hit for hit in hits[label] if _in_force(hit, period)]
    explained = set()
    for statement in draft.statements:
        label = statement.period
        if label in citable:
            known = question_amounts | _money_values(" ".join(facts[label]))
            if _supported(statement, citable[label], known):
                parts.append(Part(**statement.model_dump()))
                explained.add(label)
                continue
        logger.warning("Pernyataan ditolak karena kutipan atau nominal tidak didukung.")
        unanswered.append("Satu pernyataan tidak dapat didukung oleh pasal atau data yang tersedia.")
    for label in hits:
        if label not in explained:
            unanswered.append(f"Penjelasan untuk {label} belum didukung oleh pasal yang ditemukan.")
    return parts, unanswered


def answer(question: str, model: Model, search: Search, today: date) -> Answer:
    query = model.parse(question, today)
    result = _answer(question, query, model, search, today)
    if query.in_scope:
        result.cases = query.cases
    return result


def _answer(question: str, query: Query, model: Model, search: Search, today: date) -> Answer:
    if not query.in_scope:
        return Answer(status="not_found", message="Pertanyaan ini di luar cakupan PPh 21 pegawai tetap.")
    periods = {}
    capped = {}  # Period to the status as asked, when it named more than three dependants.
    for case in query.cases:
        if case.year is None or case.month is None:
            continue
        try:
            period = date(case.year, case.month, 1)
        except (ValueError, OverflowError):
            return Answer(status="not_found", message="Masa pajak tidak valid.")
        if not date(2022, 1, 1) <= period <= today:
            return Answer(status="not_found", message="Masa pajak harus antara Januari 2022 dan bulan ini.")
        if case.status is not None:
            try:
                status = ptkp_status(case.status)
            except ValueError as error:
                return Answer(status="not_found", message=str(error))
            if status != case.status:
                capped[period] = case.status
                case = case.model_copy(update={"status": status})
        if period in periods and periods[period] != case:
            return Answer(status="clarify", message="Satu pertanyaan hanya bisa memuat satu data pegawai per bulan. Tanyakan satu per satu.")
        periods[period] = case
    if missing := _missing(query):
        labels = ", ".join(label for _, label in missing)
        return Answer(status="clarify", message=f"Mohon lengkapi {labels} untuk masa pajak yang ditanyakan.",
                      missing=[field for field, _ in missing])

    parts = []
    facts = {}
    for period, case in periods.items():
        label = period.strftime("%Y-%m")
        facts[label] = []
        if period in capped:
            note = f"Tanggungan untuk PTKP paling banyak 3 orang, jadi {capped[period]} dihitung {case.status}."
            parts.append(Part(period=label, text=note, clauses=["pmk-101-2016/1"]))
            facts[label].append(f"{label}: {note}")
        try:
            if query.needs_amount:
                part = _withholding(case, period, label)
                parts.append(part)
                facts[label].append(f"{label}: {part.text}")
            if query.needs_rules:
                final = "adalah" if period.month == 12 else "bukan"
                facts[label].append(f"{label} {final} masa pajak terakhir.")
                if _taxes_gross_pay(period):
                    facts[label].append(
                        f"Potongan {label} adalah tarif efektif bulanan dikali penghasilan bruto tanpa pengurang. "
                        "Biaya jabatan, iuran pensiun, dan zakat baru dikurangkan pada masa pajak terakhir."
                    )
            if query.needs_rules and case.status is not None:
                facts[label].append(f"{label}: PTKP {case.status} setahun {_rupiah(ptkp(case.status))}.")
        except ValueError as error:
            return Answer(status="not_found", message=str(error))

    unanswered = []
    if query.needs_rules:
        explanations, unanswered = _explain(question, query.search_queries, model, search, periods, facts)
        parts.extend(explanations)
    if parts:
        return Answer(status="answered", parts=parts, unanswered=unanswered)
    return Answer(status="not_found", message="Jawaban belum dapat dipastikan dari pasal yang tersedia.", unanswered=unanswered)
