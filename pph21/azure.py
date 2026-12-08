"""Connect the answer workflow to Azure OpenAI and Azure AI Search."""

import os
import re
from datetime import date
from functools import cache
from itertools import batched

from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from azure.search.documents import SearchClient
from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import (
    HnswAlgorithmConfiguration,
    SearchField,
    SearchIndex,
    SimpleField,
    VectorSearch,
    VectorSearchProfile,
)
from azure.search.documents.models import VectorizedQuery
from openai import OpenAI, OpenAIError
from opentelemetry import trace
from pydantic import BaseModel

from .answer import Draft, PayrollQuery, Query
from .clauses import Clause, load_clauses, split_ayat

_tracer = trace.get_tracer(__name__)
_INDEX = "pasal"
_MANAGED_INDEXES = (_INDEX, "ayat")
_EMBEDDING = "text-embedding-3-small"

_PARSE = """\
Ubah pertanyaan staf payroll tentang PPh 21 menjadi data terstruktur. Hari ini {today}.

- Buat satu case untuk setiap masa pajak yang ditanyakan. Bulan dan tahun yang membuka pertanyaan, seperti \
"Pada Maret 2025, …", adalah masa pajak yang ditanyakan, kecuali pertanyaan menyebut masa pajak lain. Bulan \
peristiwa pegawai yang hanya menjadi latar belakang, seperti bulan pegawai menikah, bukan masa pajak yang ditanyakan.
- Isi year dan month hanya jika disebut atau jelas dari kata seperti "bulan ini". Selain itu isi null.
- gross dan pension adalah rupiah per bulan. Isi pension 0 hanya jika pengguna menyatakan tidak ada iuran. \
Jika tidak disebut, isi null.
- status ditulis seperti "TK/0" atau "K/2".
- withheld adalah potongan Januari–November yang sudah dilakukan, jika disebut.
- needs_amount benar hanya jika pengguna meminta jumlah PPh 21 yang dipotong atau dikembalikan untuk seorang \
pegawai. PTKP, biaya jabatan, tarif, dan batas bukan jumlah PPh 21.
- needs_rules benar jika pengguna meminta aturan, PTKP, tarif, batas, cara, atau alasan.
- in_scope salah untuk topik selain PPh 21 pegawai tetap, dan untuk PPh 23, pelaporan SPT, pajak yang ditanggung \
pemerintah, bonus, THR, PNS, pensiunan, pegawai tidak tetap, serta pegawai yang tidak bekerja setahun penuh. \
Jika tidak satu pun disebut, anggap pegawai tetap yang bekerja setahun penuh dan isi in_scope benar.
- Jangan menghitung atau menebak angka.
"""

_REWRITE = '- search_queries: 1–3 frasa pendek istilah pajak untuk mencari pasal, misalnya "PTKP status kawin tanggungan". Kosongkan jika in_scope salah.'

_WRITE = """\
Jawab pertanyaan staf payroll tentang PPh 21 hanya dari pasal dan fakta yang diberikan.

- Setiap statement membahas satu masa pajak. Isi period seperti pada judul pasalnya, misalnya "2024-01".
- Isi clauses dengan ID semua pasal yang mendukung statement itu. Salin ID persis tanpa nomor ayat, dan hanya \
dari masa pajak yang sama. Untuk perbandingan, tulis statement terpisah yang hanya membahas masanya sendiri.
- Jangan menghitung. Tulis angka rupiah hanya jika ada di pasal yang dikutip, fakta, atau pertanyaan. Jika jawabannya \
perlu hitungan, jelaskan caranya tanpa menulis hasilnya.
- Mulai dengan jawaban langsung. Pakai kalimat pendek yang dipahami staf payroll. Jangan menyebut hal yang tidak \
ditanyakan atau tidak memengaruhi jawaban.
- Pakai "ya" atau "tidak" hanya untuk pertanyaan ya/tidak.
- Jika pengguna bertanya apakah suatu cara berlaku, jawab "ya" hanya jika pasal untuk masa pajak itu mengatur cara \
tersebut. Jika pasalnya mengatur cara lain, jawab "tidak" lalu jelaskan cara yang berlaku.
- Jika ada bagian pertanyaan yang tidak dijawab oleh pasal, sebutkan di unanswered. Jika semuanya terjawab, \
kosongkan unanswered.
"""


@cache
def _credential() -> DefaultAzureCredential:
    return DefaultAzureCredential()


@cache
def openai_client() -> OpenAI:
    token = get_bearer_token_provider(_credential(), "https://ai.azure.com/.default")
    return OpenAI(base_url=os.environ["AZURE_OPENAI_ENDPOINT"], api_key=token, timeout=30)


@cache
def search_client(index: str = _INDEX) -> SearchClient:
    # Both timeouts default to 300 seconds, far longer than anyone waits for an answer.
    return SearchClient(os.environ["AZURE_SEARCH_ENDPOINT"], index, _credential(), connection_timeout=5, read_timeout=10)


def _embed(texts: list[str]) -> list[list[float]]:
    return [item.embedding for item in openai_client().embeddings.create(model=_EMBEDDING, input=texts).data]


def _key(clause_id: str) -> str:
    """Search keys cannot contain a slash."""
    return clause_id.replace("/", "_")


@cache
def _clauses_by_key() -> dict[str, Clause]:
    return {_key(clause.id): clause for clause in load_clauses()}


def period_filter(period: date) -> str:
    start = f"{period.isoformat()}T00:00:00Z"
    return f"valid_from le {start} and (valid_to eq null or valid_to gt {start})"


def search_index(text: str, period: date | None, index: str = _INDEX, top: int = 5) -> list[str]:
    """Return article IDs in search order. Without a period, include superseded articles."""
    with _tracer.start_as_current_span("search articles") as span:
        found = search_client(index).search(
            text,
            vector_queries=[VectorizedQuery(vector=_embed([text])[0], k_nearest_neighbors=max(50, top), fields="vector")],
            filter=period_filter(period) if period else None,
            select=["article" if index == "ayat" else "id"],
            top=top,
        )
        if index == "ayat":
            ids = [doc["article"] for doc in found]
        else:
            clauses = _clauses_by_key()
            ids = [clauses[doc["id"]].id for doc in found]
        span.set_attributes({"period": str(period), "articles": ids})
        return ids


def _remove_obsolete_documents(client: SearchClient, index: str, current_ids: set[str]) -> None:
    # Finish reading every page before deleting keys. Deletion changes page offsets.
    stale = []
    offset = 0
    page_size = 1000
    while True:
        page = list(client.search("*", select=["id"], order_by=["id asc"], top=page_size, skip=offset))
        stale.extend({"id": doc["id"]} for doc in page if doc["id"] not in current_ids)
        if len(page) < page_size:
            break
        offset += len(page)

    for batch in batched(stale, page_size):
        failed = [result.key for result in client.delete_documents(list(batch)) if not result.succeeded]
        if failed:
            raise RuntimeError(f"Dokumen gagal dihapus dari {index}: {', '.join(failed)}")


def _build_index(index: str, clauses: list[Clause]) -> None:
    if index not in _MANAGED_INDEXES:
        raise ValueError(f"Indeks tidak dikelola: {index}")
    fields = [
        SearchField(name="id", type="Edm.String", key=True),
        SearchField(name="text", type="Edm.String", searchable=True, analyzer_name="id.microsoft"),
        SearchField(name="vector", type="Collection(Edm.Single)", searchable=True,
                    vector_search_dimensions=1536, vector_search_profile_name="default"),
        SearchField(name="valid_from", type="Edm.DateTimeOffset", filterable=True),
        SearchField(name="valid_to", type="Edm.DateTimeOffset", filterable=True),
    ]
    if index == "ayat":
        fields.append(SimpleField(name="article", type="Edm.String"))
    vector_search = VectorSearch(
        algorithms=[HnswAlgorithmConfiguration(name="hnsw")],
        profiles=[VectorSearchProfile(name="default", algorithm_configuration_name="hnsw")],
    )
    SearchIndexClient(os.environ["AZURE_SEARCH_ENDPOINT"], _credential()).create_or_update_index(
        SearchIndex(name=index, fields=fields, vector_search=vector_search)
    )
    documents = []
    for clause in clauses:
        key = _key(clause.id)
        chunks = split_ayat(clause) if index == "ayat" else [clause.text]
        for n, chunk in enumerate(chunks, 1):
            doc = {
                "id": key,
                "text": chunk,
                "valid_from": f"{clause.valid_from.isoformat()}T00:00:00Z",
                "valid_to": f"{clause.valid_to.isoformat()}T00:00:00Z" if clause.valid_to else None,
            }
            if index == "ayat":
                doc.update(id=f"{key}-{n}", article=clause.id)
            documents.append(doc)

    vectors = _embed([doc["text"] for doc in documents])
    for doc, vector in zip(documents, vectors, strict=True):
        doc["vector"] = vector
    client = search_client(index)
    failed = [result.key for result in client.upload_documents(documents) if not result.succeeded]
    if failed:
        raise RuntimeError(f"Dokumen gagal diindeks di {index}: {', '.join(failed)}")
    _remove_obsolete_documents(client, index, {doc["id"] for doc in documents})
    print(f"{len(documents)} {index} diindeks.")


def build_index() -> None:
    clauses = load_clauses()
    for index in _MANAGED_INDEXES:
        _build_index(index, clauses)


_RERANK = """Pilih paling banyak lima pasal yang diperlukan untuk menjawab pertanyaan staf payroll.
Utamakan pasal yang langsung menetapkan aturan, syarat, atau langkah yang ditanyakan.
Urutkan ID dari yang paling diperlukan. Salin hanya ID kandidat yang diberikan dan sebutkan setiap ID satu kali."""


class Ranking(BaseModel):
    ids: list[str]


class AzureModel:
    def __init__(self, *, rewrite: bool = False) -> None:
        self.rewrite = rewrite
        self.input_tokens = 0
        self.output_tokens = 0

    def _ask[T: BaseModel](self, instructions: str, content: str, output: type[T], effort: str) -> T:
        # Record token counts only. Questions may contain payroll data.
        with _tracer.start_as_current_span(f"model {output.__name__}") as span:
            response = openai_client().responses.parse(
                model=os.environ.get("AZURE_OPENAI_MODEL", "gpt-5.4-mini"),
                instructions=instructions, input=content, text_format=output, reasoning={"effort": effort},
            )
            span.set_attributes({
                "gen_ai.usage.input_tokens": response.usage.input_tokens,
                "gen_ai.usage.output_tokens": response.usage.output_tokens,
            })
        self.input_tokens += response.usage.input_tokens
        self.output_tokens += response.usage.output_tokens
        if response.output_parsed is None:
            raise OpenAIError("Model tidak mengembalikan data terstruktur.")
        return response.output_parsed

    def parse(self, question: str, today: date) -> Query:
        instructions = _PARSE.format(today=today.isoformat())
        if self.rewrite:
            return self._ask(instructions + _REWRITE, question, Query, "low")
        parsed = self._ask(instructions, question, PayrollQuery, "low")
        return Query(**parsed.model_dump())

    def rerank(self, question: str, candidates: list[Clause]) -> list[str]:
        articles = "\n\n".join(f"[{clause.id}]\n{clause.text}" for clause in candidates)
        content = f"Pertanyaan: {question}\n\nPasal kandidat:\n{articles}"
        return self._ask(_RERANK, content, Ranking, "low").ids

    def write(self, question: str, hits: dict[str, list[Clause]], facts: list[str]) -> Draft:
        sections = [f"Pertanyaan: {question}", "Fakta:\n" + "\n".join(facts or ["-"])]
        for period, clauses in hits.items():
            articles = "\n\n".join(f"[{clause.id}]\n{clause.text}" for clause in clauses)
            sections.append(f"# Pasal untuk masa pajak {period}\n\n{articles or 'Tidak ada pasal yang ditemukan.'}")
        draft = self._ask(_WRITE, "\n\n".join(sections), Draft, "medium")
        for statement in draft.statements:
            # The model sometimes adds brackets or a paragraph, such as pmk-168-2023/21(1).
            statement.clauses = [
                match[0] if (match := re.search(r"[\w-]+/\d+", cited)) else cited for cited in statement.clauses
            ]
        return draft


if __name__ == "__main__":
    build_index()
