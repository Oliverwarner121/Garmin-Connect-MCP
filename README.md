# Garmin-Connect-MCP

Personal dashboard + MCP server for my own Garmin Connect data (official Personal API).

## Layout
- `backend/`: Python (uv, ruff, mypy, pytest)
- `frontend/`: Next.js App Router (pnpm, strict TS, Tailwind, Vitest)

## Setup
1. `cp .env.example .env` and fill in values (never commit `.env`)
2. `uvx pre-commit install` (blocks commits containing secrets)
3. `cd backend && uv sync && uv run pytest`
4. `cd frontend && pnpm install && pnpm dev`

## Hosting
- Vercel (Hobby) for the frontend + Python functions
- Neon Postgres (free plan) via the Vercel Marketplace
- Sync: on demand (refresh from Garmin when cached data is >15 min old) + daily Vercel Cron backfill. Hobby crons run at most once a day.

## Data safety
Raw Garmin exports (`data/`, `*.fit`) are gitignored. Test fixtures must be sanitised first.
