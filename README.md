# Silks Backend

FastAPI backend boilerplate: settings, logging, empty middlewares. No database or Alembic. Add your application code here.

## Setup

1. Copy `.env.example` to `.env` and adjust if needed.
2. Install with **uv**:
   ```bash
   uv sync
   ```
   Or with pip: `pip install -r requirements.txt`
3. Run the server:
   ```bash
   uv run python runserver.py
   ```
   Or: `uvicorn app.application:SilksAPI.get_app --factory --reload`

## Structure

- `app/application.py` – FastAPI app factory and middleware wiring.
- `app/settings.py` – Pydantic settings from env.
- `app/core/` – Logging and config.
- `app/middleware/` – Empty error and auth middlewares (pass-through).
- `app/exceptions/` – Base exception class.
- `app/routers.py` – Empty API router; add your routes here.
