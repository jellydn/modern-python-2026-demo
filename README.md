<h1 align="center">Welcome to modern-python-2026-demo 👋</h1>
<p>
  This project is a demo for modern Python 2026 with FastAPI. It showcases the
  2026 toolchain: <a href="https://docs.astral.sh/uv/">uv</a> (the successor to
  rye, which was retired in 2026) for project and package management,
  <a href="https://github.com/astral-sh/ruff">ruff</a> for linting and
  formatting, and <a href="https://docs.astral.sh/ty/">ty</a> — the Rust type
  checker that reached 1.0 in December 2026 — for type checking.
</p>

[![uv](https://img.shields.io/badge/uv-the_2026_default-blue)](https://docs.astral.sh/uv)
[![ty](https://img.shields.io/badge/ty-1.0_type_checker-purple)](https://docs.astral.sh/ty)
[![Ruff](https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/astral-sh/ruff/main/assets/badge/v2.json)](https://github.com/astral-sh/ruff)

[![IT Man - Modern development with Python in 2026](https://i.ytimg.com/vi/A8xdhC_0Hcc/hqdefault.jpg)](https://www.youtube.com/watch?v=A8xdhC_0Hcc)

## Pre-requisites

- [astral-sh/uv: an extremely fast Python package and project manager, written in Rust](https://github.com/astral-sh/uv) — installs Python, creates the virtualenv, resolves `uv.lock`, and runs commands.

> The first edition of this demo used [rye](https://github.com/astral-sh/rye).
> Rye was retired in 2026; see the official
> [Migrating to uv](https://rye.astral.sh/guide/uv/) guide.

Use a recent uv; this project is tested with uv 0.13.13. Older releases, such
as uv 0.12.x, can download only release candidates of Python 3.15, so `uv sync`
fails. Update uv first: run `uv self update` if you used the standalone
installer, or upgrade it with your package manager (for example
`brew upgrade uv` or `pipx upgrade uv`).

## Install

```sh
  uv sync
```

Creates the virtualenv (Python 3.15, per `.python-version`) and installs the
project plus the `dev` dependency group — all resolved from the committed
`uv.lock`.

## Usage

```sh
  uv run uvicorn modern_python_2026_demo.main:app --reload
```

[![Run dev command](https://i.gyazo.com/aece13aeaf4ab3b984ea04d3c3137113.gif)](https://gyazo.com/aece13aeaf4ab3b984ea04d3c3137113)

## Run tests

```sh
  uv run pytest
```

Uses FastAPI's `TestClient` (httpx2) — no server or network needed.

## Format code

```sh
  uv run ruff format
```

[![Format code](https://i.gyazo.com/a8765a6625a1adc5287f108ae6f43214.png)](https://gyazo.com/a8765a6625a1adc5287f108ae6f43214)

## Lint code

```sh
  uv run ruff check
```

[![Lint code](https://i.gyazo.com/2a87caee50e46ef96dbd4b940b0506f9.png)](https://gyazo.com/2a87caee50e46ef96dbd4b940b0506f9)

## Type check

```sh
  uv run ty check
```

[ty](https://astral.sh/blog/ty-1.0) is Astral's Rust type checker — 10-100x
faster than mypy/Pyright — and reached 1.0 in December 2026. Configuration
lives in `[tool.ty]` in `pyproject.toml`.

## Docker

```sh
docker-compose up
```

The [Dockerfile](Dockerfile) is a uv multi-stage build: the builder installs
exactly what `uv.lock` pins with `uv sync --frozen`, and the runtime image
carries only the resolved virtualenv.

## Deploy to Fly.io

```sh
fly launch
```

## Resources

- [uv documentation](https://docs.astral.sh/uv/)
- [Migrating to uv (from rye)](https://rye.astral.sh/guide/uv/)
- [ty: an extremely fast Python type checker and language server](https://astral.sh/blog/ty-1.0)
- [The Ruff Formatter: An extremely fast, Black-compatible Python formatter](https://astral.sh/blog/the-ruff-formatter)
- [uv: Python packaging in Rust](https://astral.sh/blog/uv)
- [FastAPI](https://fastapi.tiangolo.com/)

## Author

👤 **Huynh Duc Dung**

- Website: https://productsway.com/
- Twitter: [@jellydn](https://twitter.com/jellydn)
- Github: [@jellydn](https://github.com/jellydn)

## Show your support

Give a ⭐️ if this project helped you!

[![kofi](https://img.shields.io/badge/Ko--fi-F16061?style=for-the-badge&logo=ko-fi&logoColor=white)](https://ko-fi.com/dunghd)
[![paypal](https://img.shields.io/badge/PayPal-00457C?style=for-the-badge&logo=paypal&logoColor=white)](https://paypal.me/dunghd)
[![buymeacoffee](https://img.shields.io/badge/Buy_Me_A_Coffee-FFDD00?style=for-the-badge&logo=buy-me-a-coffee&logoColor=black)](https://www.buymeacoffee.com/dunghd)
