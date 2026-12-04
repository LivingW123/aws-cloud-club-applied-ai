# System Designs

High-level system design for Ask Rice, a campus assistant that answers questions using live Rice data. The MVP is dining; the design leaves room for later features.

## Tech Stack

| Layer | Choice |
|---|---|
| Frontend | React Native |
| Backend | FastAPI (Python) |
| Database | PostgreSQL (+ pgvector for search, later) |
| Agent | PydanticAI, simple agent loop per query |
| LLM | A cheap model, configurable through PydanticAI |
| Evaluation | DeepEval |
| Observability | CloudWatch (app health) + Logfire (agent traces) |

## 1. High-Level Architecture

The main building blocks of Ask Rice. See section 6 for how ingestion works and why it is separate from serving.

```mermaid
flowchart TB
    subgraph Ingestion["Ingestion (scheduled)"]
        Sched[Scheduler] --> Conn[Connectors<br/>fetch → normalize → upsert]
    end

    User([User]) --> FE[React Native app]
    FE --> API[API Layer<br/>API Gateway + Auth]
    API --> Agent[FastAPI +<br/>PydanticAI agent]

    Agent <--> LLM[LLM via PydanticAI<br/>Claude, ChatGPT or DeepSeek]
    Agent <--> Tools[Tools]
    Agent <--> RAG[Retrieval / RAG]

    DB[(PostgreSQL<br/>campus data · chat history · pgvector)]
    Conn -->|writes campus data| DB
    Tools --> DB
    Agent <-->|chat history| DB
    RAG -->|vector search| DB
    Tools --> Live[Live APIs<br/>TransLoc, short cache]
    Agent --> Logs[Logging<br/>CloudWatch + Logfire]
```

## 2. The Agent Loop

How the agent reasons and acts until the task is done. PydanticAI runs this loop for us inside `agent.run()`.

```mermaid
flowchart LR
    Start([User request]) --> Think[LLM decides<br/>next step]
    Think -->|Needs info / action| Tool[Call a tool]
    Tool --> Observe[Return result<br/>to LLM]
    Observe --> Think
    Think -->|Has answer| Done([Respond to user])
```

## 3. Request Flow (Sequence)

What happens step by step when a user sends a message.

```mermaid
sequenceDiagram
    participant U as User
    participant A as Agent
    participant L as LLM
    participant T as Tool

    U->>A: Ask a question
    A->>L: Prompt + available tools
    L-->>A: "Call tool X with input Y"
    A->>T: Run tool X(Y)
    T-->>A: Tool result
    A->>L: Prompt + tool result
    L-->>A: Final answer
    A-->>U: Response
```

## 4. RAG (Retrieval-Augmented Generation)

How the agent looks things up in our own data. This is the plan for feature 2 (general information).

```mermaid
flowchart LR
    subgraph Ingestion
        Docs[(Rice web pages<br/>via connectors)] --> Chunk[Split into chunks]
        Chunk --> Embed1[Create embeddings]
        Embed1 --> VDB[(pgvector<br/>in PostgreSQL)]
    end

    subgraph Query
        Q([User question]) --> Embed2[Embed question]
        Embed2 --> Search[Find similar chunks]
        VDB --> Search
        Search --> LLM[LLM answers<br/>using chunks]
        LLM --> Ans([Answer])
    end
```

## 5. Multi-Agent (Future, Not in MVP)

One supervisor agent delegates to specialized agents. The MVP uses a single agent; consider this only if one agent can't handle the number of domains well.

```mermaid
flowchart TB
    User([User]) --> Sup[Supervisor Agent]
    Sup --> R[Research Agent]
    Sup --> D[Data Agent]
    Sup --> W[Writer Agent]
    R --> Sup
    D --> Sup
    W --> Sup
    Sup --> Out([Final response])
```

## 6. Dining: Ingestion vs. Serving (MVP)

This section is specific to the dining MVP: scraping each Rice servery's options for every meal (breakfast, lunch, dinner).

We do **not** scrape the servery menus while answering a question. A scheduled scraper collects every servery's menu for each meal, and writes clean, structured rows to Postgres. The agent then answers from the database.

Why:
- **Speed and reliability:** answers don't wait on page fetches, and a menu-page layout change breaks the scraper (which we can monitor) instead of live answers.
- **Notifications need it:** meal alerts ("your favorite dish is at a servery tonight") require today's menus to be stored before anyone asks.
- **Better answers from a cheap model:** structured menu rows are much easier for it to use than raw HTML.

```mermaid
flowchart TB
    subgraph Ingestion["Ingestion (scheduled, daily + before each meal)"]
        Sched[Scheduler<br/>cron / EventBridge] --> Scraper[Servery menu scraper<br/>each servery × each meal]
        Scraper --> Norm[Normalize<br/>dish, dietary tags, station]
    end

    Norm --> DB[(PostgreSQL<br/>menu items, servery hours)]

    subgraph Serving["Serving (per query)"]
        App([React Native app]) --> API[FastAPI /chat]
        API --> Agent[PydanticAI agent]
        Agent --> Tools[Dining tools<br/>get_menus, get_servery_hours]
    end

    Tools --> DB
```

What gets stored for each menu item:
- **servery**, **date**, **meal** (breakfast / lunch / dinner)
- **dish name**, plus dietary tags (vegetarian, vegan, allergens) when the menu lists them
- **source_url** and **fetched_at**, so answers can link to the servery's menu and say how fresh it is (for example, "as of 7:05am")

The scraper runs once each morning for the full day, then re-checks shortly before each meal in case a menu changed. Servery hours are stored alongside menus so the agent can tell whether a servery is open.

Later features (shuttle, events, general info) follow the same pattern: their own scheduled scrapers or connectors writing to Postgres. Data that changes by the minute, like shuttle arrivals, is the exception and gets a live API call with a short cache.

## 7. Evaluation and Observability

DeepEval is the evaluation framework. To make evals repeatable and useful:

- **Frozen test data:** menus change daily, so evals run against a seeded database snapshot, not live data.
- **Golden dataset:** 30–50 real student questions, each with the tools it should call and the key facts the answer must include. Include out-of-scope and trick questions.
- **Metrics:**
  - Tool correctness: did it call the right tools with the right arguments?
  - Faithfulness: does the answer stick to what the tools returned (no hallucination)?
  - Citation: does the answer include a source?
- **Tracing** (separate from evals): Logfire integrates natively with PydanticAI for per-request traces of model calls and tool calls.
- **Query logging:** store real user questions in Postgres. They grow the golden dataset and show which feature to build next.

## 8. Folder Structure

One repo with the app, the backend and the docs. Inside the backend, each MVP gets its own domain folder with the same shape (models, ingestion, tools, rules), so adding a feature means adding a folder, not changing existing ones.

```
ask-rice/
├── README.md                   # how to run everything locally
├── docker-compose.yml          # Postgres (+ pgvector) for local dev
├── .env.example                # model API keys, DB URL (no real secrets)
├── docs/
│   ├── system-designs.md
│   ├── milestones.md
│   ├── business-rules.md
│   └── weekly-updates.md
│
├── app/                        # React Native (Expo)
│   ├── src/
│   │   ├── app/                # screens (expo-router): chat, favorites, onboarding, sign-in
│   │   ├── components/         # MessageBubble, SourceLink, AsOfBadge, SuggestedChips
│   │   ├── api/                # client.ts: calls /chat, /favorites
│   │   └── types/              # shared request/response types
│   └── package.json
│
└── backend/                    # FastAPI + PydanticAI
    ├── pyproject.toml
    ├── app/
    │   ├── main.py             # FastAPI app, mounts routers
    │   ├── config.py           # settings: model name, DB URL, Houston timezone
    │   ├── db.py               # Postgres connection / session
    │   │
    │   ├── api/                # HTTP routes only, no logic
    │   │   ├── chat.py         # POST /chat (streaming)
    │   │   ├── favorites.py
    │   │   └── users.py        # onboarding preferences
    │   │
    │   ├── agent/              # agent core
    │   │   ├── agent.py        # PydanticAI Agent, registers each domain's toolset
    │   │   ├── prompts.py      # system prompt (+ current Houston time)
    │   │   ├── output.py       # Answer model: answer + sources[]
    │   │   └── history.py      # load/save message_history in Postgres
    │   │
    │   ├── domains/            # one folder per MVP, same shape each time
    │   │   ├── dining/         # MVP 1
    │   │   │   ├── models.py   # Pydantic models: MenuItem, ServeryHours
    │   │   │   ├── tables.py   # DB tables
    │   │   │   ├── scraper.py  # fetch → parse → normalize → upsert (no LLM)
    │   │   │   ├── tools.py    # get_menus, get_servery_hours, add_favorite
    │   │   │   ├── rules.py    # dining business rules (in code, not the prompt)
    │   │   │   └── alerts.py   # match favorites to today's menus
    │   │   ├── shuttle/        # MVP 2
    │   │   │   ├── models.py
    │   │   │   ├── provider.py # ShuttleProvider interface + live feed (~30s cache)
    │   │   │   ├── ingest.py   # routes/stops/landmarks, daily
    │   │   │   ├── tools.py    # find_stop, get_next_arrivals, get_route_status, routes_between
    │   │   │   └── rules.py
    │   │   └── info/           # MVP 3
    │   │       ├── allowlist.yaml  # the ~20–50 public Rice pages
    │   │       ├── crawler.py  # fetch allowlisted pages → clean text → Postgres
    │   │       ├── embed.py    # chunk + embed into pgvector
    │   │       └── tools.py    # search_rice_info
    │   │
    │   ├── jobs/               # scheduled entry points (cron / EventBridge)
    │   │   ├── run_dining_scrape.py
    │   │   ├── run_dining_alerts.py
    │   │   └── run_shuttle_ingest.py
    │   │
    │   └── common/
    │       ├── sources.py      # shared Source(source_url, fetched_at)
    │       └── time.py         # Houston time helpers
    │
    ├── migrations/             # Alembic: the shared DB contract
    ├── seeds/                  # frozen test data: sample menus, saved HTML, shuttle responses
    └── tests/
        ├── unit/               # one test per business rule, mirrors domains/
        │   ├── dining/
        │   └── shuttle/
        └── evals/              # DeepEval
            ├── golden/         # dining.jsonl, shuttle.jsonl, info.jsonl
            └── test_agent.py   # runs the golden set against seeds/
```

Notes:
- **Each domain's `tools.py`** exposes a PydanticAI `FunctionToolset`; `agent.py` only registers them.
- **`api/` stays thin:** routes call the agent or the database, so tools and the agent can be tested without the server.
- **`jobs/` is separate from `domains/`:** jobs are only scheduled entry points, which keeps ingestion apart from serving (section 6).
- **Dining menus are not embedded:** they are structured rows, so SQL filters (and Postgres text matching for dish names) answer exactly. pgvector is for MVP 3 page text.
- **Create folders when needed:** `shuttle/` and `info/` are added when those MVPs start. `SignIn`, `FavoritesScreen` and `SuggestedChips` can wait until dining alerts are built.

## 9. Dependencies

What each part of the stack needs. **When** says what to install during project setup ("Setup") and what can wait for a later MVP.

### Backend (Python)

| Package | Purpose | When |
|---|---|---|
| `fastapi`, `uvicorn[standard]` | API server and streaming `/chat` | Setup |
| `pydantic`, `pydantic-settings` | Models and settings from `.env` | Setup |
| `pydantic-ai-slim[anthropic,openai]` | Agent loop (the `openai` extra also covers DeepSeek, which uses an OpenAI-compatible API) | Setup |
| `sqlalchemy` (2.x), `asyncpg` | Postgres access | Setup |
| `alembic` | Database migrations (the shared table contract) | Setup |
| `httpx` | Fetching pages and live feeds, and calling the Expo push API | Setup |
| `beautifulsoup4`, `lxml` | Parsing servery menu HTML | MVP 1 |
| `apscheduler` | Running scheduled jobs locally (EventBridge in production) | MVP 1 |
| `logfire[fastapi]` | Agent and request tracing | MVP 1 |
| `cachetools` | ~30-second cache for live shuttle arrivals | MVP 2 |
| `pgvector` | Vector column type for SQLAlchemy | MVP 3 |
| `trafilatura` | Extracting main text from Rice pages | MVP 3 |
| `openai` (or `voyageai`) | Embeddings (Anthropic has no embeddings API) | MVP 3 |
| `pyyaml` | Reading `allowlist.yaml` | MVP 3 |

Houston time uses Python's built-in `zoneinfo`; no package needed.

### Backend Dev and Testing

| Package | Purpose |
|---|---|
| `uv` | Package and virtual environment manager |
| `pytest`, `pytest-asyncio` | Unit tests for business rules |
| `deepeval` | Agent evals against the golden set |
| `ruff` | Linting and formatting |

### App (React Native)

| Package | Purpose | When |
|---|---|---|
| `expo`, `react`, `react-native` (TypeScript, via `create-expo-app`) | The app | Setup |
| `expo-router` | Screen navigation (chat, favorites, onboarding) | Setup |
| `expo/fetch` (built into Expo SDK 52+) | Streaming `/chat` responses | Setup |
| `eslint`, `prettier` | Linting and formatting | Setup |
| `@react-native-async-storage/async-storage` | Saving user ID and onboarding preferences on the device | MVP 1 |
| `react-native-markdown-display` | Rendering bold text, lists and links in answers | MVP 1 |
| `expo-notifications`, `expo-device` | Dining alert push notifications | MVP 1 (alerts) |

### Database and Local Services

| Item | Notes |
|---|---|
| PostgreSQL 16 via Docker (`pgvector/pgvector:pg16` image) | One image covers all MVPs |
| `pg_trgm` extension | Fuzzy dish-name matching; built into Postgres, enabled in a migration |
| `vector` extension | MVP 3; included in the same image |
| Docker Desktop + `docker-compose.yml` | Everyone runs the same database locally |

### Accounts and API Keys

Stored in `.env`, never committed.

| Service | Needed for | When |
|---|---|---|
| Anthropic / OpenAI / DeepSeek API key | The LLM (one is enough to start) | Setup |
| Expo account + Expo Go app | Testing the app and push notifications | Setup |
| Logfire (free tier) | Traces | MVP 1 |
| OpenAI or Voyage embeddings key | MVP 3 | MVP 3 |
| AWS (API Gateway, EventBridge, CloudWatch, RDS) | Deployment, once something works end to end | Later |

The shuttle feeds are public endpoints and need no key. Sign-in (e.g. Cognito or Rice SSO) is left out until dining alerts are built.
