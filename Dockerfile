# syntax=docker/dockerfile:1
#
# uv multi-stage build. The builder installs exactly what uv.lock says with
# `uv sync --frozen`; the runtime image carries only the Python runtime and
# the resolved virtualenv, so no pip/uv or build cache leaks into production.
FROM ghcr.io/astral-sh/uv:python3.14-trixie-slim AS builder

WORKDIR /app

ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_NO_DEV=1

# Resolve dependencies first (layer-cached while the source code changes).
# README.md is copied too: hatchling builds the wheel from pyproject and needs
# the declared `readme` file present.
COPY pyproject.toml uv.lock README.md ./
RUN uv sync --frozen --no-install-project

# Install the project itself, non-editable, into the venv.
COPY src ./src
RUN uv sync --frozen --no-editable

FROM python:3.14-slim

WORKDIR /app
ENV PATH="/app/.venv/bin:$PATH"

COPY --from=builder /app/.venv /app/.venv

EXPOSE 8000
CMD ["uvicorn", "modern_python_2024_demo.main:app", "--host", "0.0.0.0", "--port", "8000"]
