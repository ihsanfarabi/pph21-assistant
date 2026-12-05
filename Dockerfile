FROM ghcr.io/astral-sh/uv:python3.14-trixie-slim
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev
COPY pph21 pph21
USER nobody
EXPOSE 8000
CMD [".venv/bin/uvicorn", "pph21.main:app", "--host", "0.0.0.0", "--port", "8000"]
