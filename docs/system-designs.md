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
