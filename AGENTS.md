# AGENTS

This repository uses a simple layered structure:

- `app/api` contains FastAPI routes.
- `app/services` contains business logic.
- `app/repositories` contains database access helpers.
- `app` root modules provide configuration, database, Redis, and schemas.
- `migrations` contains SQL bootstrap scripts.
- `scripts` contains helper scripts for local development.
- `tests` contains API-focused tests.

Guidelines:

- Keep route handlers thin and push logic into services.
- Keep SQLAlchemy session lifecycle in `app/db.py`.
- Prefer Pydantic schemas for request/response contracts.
- Use Redis sorted sets for cached leaderboard views.
