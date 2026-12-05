"""Run the API with Azure: uv run --env-file .env uvicorn pph21.main:app"""

import os
from datetime import date

from microsoft.opentelemetry import use_microsoft_opentelemetry

# Tracing must start before FastAPI and OpenAI are imported.
if os.environ.get("APPLICATIONINSIGHTS_CONNECTION_STRING"):
    use_microsoft_opentelemetry(enable_azure_monitor=True)

from .answer import answer  # noqa: E402
from .api import create_app  # noqa: E402
from .azure import AzureModel, search  # noqa: E402

_model = AzureModel()
app = create_app(lambda question: answer(question, _model, search, date.today()))
