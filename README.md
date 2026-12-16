# Vela

A free WhatsApp job-match service for fresh grads in Pakistan. Send your CV, get your 5 best-fitting jobs every day.

## Run locally

```bash
uv sync
uv run uvicorn app.main:app --reload
```

Then open http://localhost:8000/health.

## Test

```bash
uv run pytest
uv run ruff check .
```

## Branches

`feature/*` → PR into `develop` → `main` at the end of each phase.
