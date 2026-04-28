# syntax=docker/dockerfile:1.7-labs

FROM mcr.microsoft.com/playwright/python:v1.49.0-noble AS base

ENV UV_LINK_MODE=copy \
    UV_COMPILE_BYTECODE=1 \
    UV_PYTHON_DOWNLOADS=never

COPY --from=ghcr.io/astral-sh/uv:0.9 /uv /uvx /bin/

WORKDIR /app
COPY pyproject.toml uv.lock* ./
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --frozen --no-install-project --no-dev || uv sync --no-install-project --no-dev

COPY src ./src
RUN --mount=type=cache,target=/root/.cache/uv uv sync --no-dev

ENV PATH="/app/.venv/bin:$PATH" \
    HEADLESS=true
ENTRYPOINT ["{{ project_slug_underscore }}", "run"]
