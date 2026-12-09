from __future__ import annotations

from typing import Annotated

from fastapi import FastAPI, Query

app = FastAPI(
    title="Modern Python 2026 Demo",
    summary="FastAPI on top of the uv, ruff and ty toolchain",
    version="0.1.0",
)


@app.get("/")
def read_root() -> dict[str, str]:
    return {"Hello": "World"}


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "ok", "message": "I'm alive"}


@app.get("/items/{item_id}")
def read_item(
    item_id: int,
    q: Annotated[str | None, Query(max_length=50)] = None,
) -> dict[str, int | str | None]:
    return {"item_id": item_id, "q": q}
