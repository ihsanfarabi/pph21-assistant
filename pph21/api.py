"""HTTP interface for the PPh 21 answer workflow."""

from collections import Counter
from collections.abc import Callable
from datetime import UTC, date, datetime
from pathlib import Path
from threading import Lock
from typing import Annotated

from azure.core.exceptions import AzureError
from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import FileResponse, JSONResponse
from openai import OpenAIError
from pydantic import BaseModel, StringConstraints

from .answer import Answer
from .clauses import load_clauses


class AskRequest(BaseModel):
    question: Annotated[str, StringConstraints(min_length=1, max_length=1000, strip_whitespace=True)]


class Source(BaseModel):
    id: str
    article: int
    text: str
    url: str
    page: int | None


class AskResponse(Answer):
    sources: list[Source]


def _today() -> date:
    return datetime.now(UTC).date()


class DailyLimit:
    """Keep the public demo affordable.

    Counts live in memory, so run one replica. They restart from zero whenever the app restarts.
    """

    def __init__(self, per_visitor: int, total: int) -> None:
        self._per_visitor, self._total = per_visitor, total
        self._day: date | None = None
        self._counts: Counter[str] = Counter()
        self._lock = Lock()

    def allow(self, visitor: str) -> bool:
        with self._lock:
            if (today := _today()) != self._day:
                self._day, self._counts = today, Counter()
            if self._counts[visitor] >= self._per_visitor or self._counts.total() >= self._total:
                return False
            self._counts[visitor] += 1
            return True


def _visitor(request: Request) -> str:
    # Visitors can send this header themselves. Only the last address comes from Azure Container Apps.
    forwarded = request.headers.get("X-Forwarded-For", "").rsplit(",", 1)[-1].strip()
    return forwarded or (request.client.host if request.client else "")


def create_app(ask: Callable[[str], Answer], visitor_limit: int = 10, daily_limit: int = 30) -> FastAPI:
    app = FastAPI(title="Asisten PPh 21")
    limit = DailyLimit(visitor_limit, daily_limit)
    sources = {clause.id: Source.model_validate(clause, from_attributes=True) for clause in load_clauses()}

    @app.exception_handler(RequestValidationError)
    async def invalid_question(request: Request, exc: RequestValidationError) -> JSONResponse:
        return JSONResponse(status_code=422, content={"detail": "Kirim pertanyaan berupa teks sepanjang 1–1.000 karakter."})

    @app.get("/", include_in_schema=False)
    def page() -> FileResponse:
        return FileResponse(Path(__file__).parent / "index.html")

    @app.post("/ask")
    def ask_question(body: AskRequest, request: Request) -> AskResponse:
        if not limit.allow(_visitor(request)):
            raise HTTPException(429, "Batas pertanyaan hari ini sudah tercapai. Coba lagi besok.")
        try:
            result = ask(body.question)
        except (OpenAIError, AzureError) as exc:
            raise HTTPException(503, "Layanan untuk menjawab pertanyaan sedang tidak tersedia. Coba lagi nanti.") from exc
        cited = dict.fromkeys(clause_id for part in result.parts for clause_id in part.clauses)
        return AskResponse(**result.model_dump(), sources=[sources[clause_id] for clause_id in cited])

    return app
