# Ask Rice

A campus assistant for Rice students. Design docs are in `docs/` (start with `system-designs.md` and `milestones.md`).

| Folder | What's in it |
|---|---|
| `app/` | React Native app (Expo, TypeScript, expo-router) |
| `backend/` | FastAPI + PydanticAI agent, scrapers, tools, evals |
| `docs/` | System design, milestones, weekly updates |

## Prerequisites

- [uv](https://docs.astral.sh/uv/) (Python packages)
- Node.js 20+ and npm
- Docker Desktop (local Postgres)
- Expo Go on your phone (optional, for testing on a device)

## Run It Locally

**1. Database**

```bash
docker compose up -d
```

**2. Backend** (http://localhost:8000, docs at /docs)

```bash
cd backend
cp .env.example .env        # add one LLM API key
uv sync
uv run alembic upgrade head
uv run uvicorn app.main:app --reload
```

**3. App**

```bash
cd app
cp .env.example .env
npm install
npx expo start
```

## Tests

```bash
cd backend
uv run pytest
uv run ruff check .
```

## Working Together

- Work on a branch and open a pull request (what, why, how you tested it).
- Shared contracts: `backend/app/domains/*/models.py` and `backend/migrations/`. Tell the team before changing them.
- Never commit `.env` or API keys.
