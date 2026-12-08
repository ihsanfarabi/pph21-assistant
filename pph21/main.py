"""Run the API with Azure: uv run --env-file .env uvicorn pph21.main:app"""

import os
from datetime import date

from microsoft.opentelemetry import use_microsoft_opentelemetry

# Tracing must start before FastAPI and OpenAI are imported.
if os.environ.get("APPLICATIONINSIGHTS_CONNECTION_STRING"):
    use_microsoft_opentelemetry(enable_azure_monitor=True)

from . import azure  # noqa: E402
from .answer import answer  # noqa: E402
from .api import create_app  # noqa: E402
from .retrieval import Retriever  # noqa: E402

# No development variant improved recall within the three-second p95 allowance.
RETRIEVAL: frozenset[str] = frozenset()
_model = azure.AzureModel(rewrite="rewrite" in RETRIEVAL)
search = Retriever(azure.search_index, RETRIEVAL, _model.rerank if "rerank" in RETRIEVAL else None)
app = create_app(lambda question: answer(question, _model, search, date.today()))
