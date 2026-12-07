"""Load the official articles and select those in force on a given date."""

import re
from dataclasses import dataclass
from datetime import date
from pathlib import Path

import yaml

_DATA = Path(__file__).parent / "data"
_ARTICLE_HEADING = re.compile(r"^## Pasal (\d+)[ \t]*$", re.MULTILINE)
_AYAT = re.compile(r"^\(\d+\)\s", re.MULTILINE)
_PAGE = re.compile(r"^<!-- halaman (\d+) -->")


@dataclass(frozen=True)
class Clause:
    id: str
    source: str
    article: int
    text: str
    url: str
    page: int | None
    valid_from: date
    valid_to: date | None


def load_clauses() -> list[Clause]:
    sources = yaml.safe_load((_DATA / "sources.yaml").read_text(encoding="utf-8"))
    end_dates = {
        previous: source["valid_from"]
        for source in sources.values()
        for previous in source["replaces"]
    }
    clauses = []
    for source_id, source in sources.items():
        document = (_DATA / "text" / f"{source_id}.md").read_text(encoding="utf-8")
        sections = _ARTICLE_HEADING.split(document)
        for number, body in zip(sections[1::2], sections[2::2], strict=True):
            body = body.strip()
            page = None
            if marker := _PAGE.match(body):
                page = int(marker[1])
                body = body[marker.end():].strip()
            clauses.append(Clause(
                id=f"{source_id}/{number}",
                source=source_id,
                article=int(number),
                text=body,
                url=source["url"],
                page=page,
                valid_from=source["valid_from"],
                valid_to=end_dates.get(source_id),
            ))
    return clauses


def split_ayat(clause: Clause) -> list[str]:
    """Keep the introduction with the first numbered paragraph."""
    markers = [match.start() for match in _AYAT.finditer(clause.text)]
    bounds = [0, *markers[1:], len(clause.text)]
    return [f"Pasal {clause.article}\n{clause.text[start:end]}" for start, end in zip(bounds, bounds[1:])]


def valid_clauses(period: date) -> list[Clause]:
    """The replacement takes effect on the exclusive end date of the old rule."""
    return [
        clause for clause in load_clauses()
        if clause.valid_from <= period and (clause.valid_to is None or period < clause.valid_to)
    ]
