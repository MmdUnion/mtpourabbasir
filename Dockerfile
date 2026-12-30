FROM python:3.13-slim AS builder
ENV POETRY_VIRTUALENVS_IN_PROJECT=true PIP_NO_CACHE_DIR=1
WORKDIR /app
RUN pip install "poetry==2.1.3"
COPY pyproject.toml poetry.lock ./
RUN poetry install --only main --no-root --no-interaction

FROM python:3.13-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
RUN apt-get update \
    && apt-get install -y --no-install-recommends curl \
    && rm -rf /var/lib/apt/lists/*
RUN useradd --system --no-create-home appuser
COPY --from=builder /app/.venv ./.venv
COPY main.py ./
COPY static ./static
COPY templates ./templates
COPY seo ./seo
USER appuser
EXPOSE 8000
CMD [".venv/bin/uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]