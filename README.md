# leaderboard-classic

A small FastAPI leaderboard service backed by PostgreSQL and Redis.

## Features

- Submit player scores
- Fetch global leaderboard rankings
- Persist player and score data in PostgreSQL
- Cache leaderboard rankings in Redis sorted sets

## Quick start

1. Copy `.env.example` to `.env`.
2. Start services:

```bash
docker compose up --build
```

3. Seed demo players:

```bash
python scripts/seed_players.py
```

4. Open the API docs at `http://localhost:8000/docs`.

## Endpoints

- `POST /scores` submit a score
- `GET /leaderboard` fetch the global leaderboard
- `GET /health` basic health check

## Local testing

```bash
pytest
```
