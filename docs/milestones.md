# Functional Requirements & Milestones

> **Status:** Draft · **Last updated:** 2026-11-19
> Initial version due by the end of Phase 2. Update as the design changes.

## Project Summary

**Ask Rice** is a campus assistant for Rice students. It answers everyday questions (what's for dinner, when the next shuttle comes, where to get help) in one chat, using up-to-date Rice data and linking to the source.

## Core Features

What the project **must** do. Each core feature is one MVP, built in order.

| # | Feature | Description | Owner |
|---|---------|-------------|-------|
| C1 | **MVP 1: Dining** | Scrape every servery's menu for each meal (breakfast, lunch, dinner) daily. The agent answers menu and hours questions, and signed-up users get alerts for their favorite dishes. | |
| C2 | **MVP 2: Shuttle updates** | Store Rice shuttle routes, stops and service hours. The agent answers "when is the next shuttle to X?" using live arrival estimates, and says whether a route is running. | |
| C3 | **MVP 3: General Rice information** | Crawl a fixed allowlist of public Rice web pages (academic help, advising, offices, "who to call"). The agent answers questions from them and cites the source page. | |

## Optional Features

What we'll add **if time allows**.

| # | Feature | Description | Priority |
|---|---------|-------------|----------|
| O1 | Sports & events | Scheduled scraping of public event and athletics listings | Med |
| O2 | Shuttle alerts | Notify a user when their shuttle is a few minutes away | Med |
| O3 | More departmental websites | Expand the MVP 3 allowlist (Business School, Music School, ...) | Med |
| O4 | Social media & GroupMe | Pull campus announcements from social channels | Low |
| O5 | Rice Thresher news feed | Present Thresher articles in a more engaging format | Low |
| O6 | Community Q&A | Reddit/Quora-style student questions and answers | Low |

## MVP Definition

The specific features our Minimum Viable Product will have. All three MVPs share one chat: the agent picks the right tools, and the student never chooses a "mode".

### MVP 1: Dining

**Done when a user can:**
- [ ] Ask what's on the menu at any servery for any meal today, and get an answer linked to the menu page
- [ ] Ask which serveries are open right now, or at a given time
- [ ] Filter by dietary needs (e.g. vegetarian, vegan) when the menu lists them
- [ ] Sign up for alerts and get notified when a favorite dish is served

**Behind the scenes:**
- [ ] Menus for all serveries and meals are scraped and stored before breakfast each day, with a re-check before each meal
- [ ] Every menu item has `source_url` and `fetched_at`

### MVP 2: Shuttle updates

**Done when a user can:**
- [ ] Ask "when is the next shuttle to X?" from a stop or place name (e.g. "BRC", "Shepherd School"), and get live arrival times
- [ ] Ask whether a route is running, and its service hours
- [ ] Ask which routes go between two places, with an estimated ride time

**Behind the scenes:**
- [ ] Routes, stops and landmarks are stored in Postgres and refreshed daily
- [ ] Service hours are entered as a structured table
- [ ] Live arrivals are fetched with a ~30-second cache, behind a `ShuttleProvider` interface
- [ ] The agent says clearly when live data is unavailable or a route isn't running

### MVP 3: General Rice information

**Done when a user can:**
- [ ] Ask where to get help (tutoring, advising, office hours, the right office for a problem), and get an answer with a source link
- [ ] Ask about the offices and services covered by the allowlist
- [ ] Get an honest "I'm not sure, here's where to look" for questions outside the indexed pages

**Behind the scenes:**
- [ ] An allowlist of ~20–50 high-value public Rice pages is crawled on a schedule, chunked and stored with pgvector
- [ ] Structured facts (office contacts, hours, locations) are kept in tables, not only in text chunks
- [ ] Most golden-set questions (target: 80%) are answered correctly with a citation

**Out of scope for MVPs:**
- Sites behind Rice login (Esther, Handshake, 12twenty, private OwlNest pages): link to them instead
- Social media, GroupMe, Thresher redesign, community Q&A (see Optional Features)
- Booking or actions on the student's behalf (e.g. requesting the on-demand Night Owl shuttle)

## Timeline

Which features will be finished by which week, following the program phases. Buffer weeks are built in.

| Phase | Dates | Focus |
|-------|-------|-------|
| Phase 2 | Nov 16 – Dec 4, 2026 | Project architecture & development setup |
| Phase 3 | Jan 11 – Feb 28, 2027 | MVP 1 (Dining) and MVP 2 (Shuttle updates) |
| Phase 4 | Mar 1 – Apr 4, 2027 | MVP 3 (General Rice information) + final demo |

| Dates | Phase | Milestone / Features | Status |
|-------|-------|----------------------|--------|
| Nov 16 – Nov 20 | Phase 2 | System design, tech stack, `milestones.md` initial version | ✅ Done |
| Nov 23 – Nov 27 | Phase 2 | Repo setup (React Native, FastAPI, Postgres); dining menu scraper prototype _(Thanksgiving week)_ | 🟨 In progress |
| Nov 30 – Dec 4 | Phase 2 | Agent skeleton with one tool; DeepEval setup; shuttle feed check | 🟨 In progress |
| Dec 5 – Jan 10 | Break | No planned work | — |
| Jan 11 – Jan 24 | Phase 3 | Dining: scheduled scraper, database tables, agent tools | ⬜ |
| Jan 25 – Jan 31 | Phase 3 | Dining alerts; **MVP 1: Dining** complete | ⬜ |
| Feb 1 – Feb 14 | Phase 3 | Shuttle: routes/stops ingestion, live arrivals, agent tools | ⬜ |
| Feb 15 – Feb 21 | Phase 3 | Shuttle evals and fixes; **MVP 2: Shuttle updates** complete | ⬜ |
| Feb 22 – Feb 28 | Phase 3 | **Buffer** | ⬜ |
| Mar 1 – Mar 14 | Phase 4 | General info: page allowlist, crawler, pgvector search, agent tool | ⬜ |
| Mar 15 – Mar 21 | Phase 4 | Evals and fixes; **MVP 3: General Rice information** complete | ⬜ |
| Mar 22 – Mar 28 | Phase 4 | **Buffer** / optional features | ⬜ |
| Mar 29 – Apr 4 | Phase 4 | Final demo prep | ⬜ |

_Status key: ⬜ Not started · 🟨 In progress · ✅ Done_

## Change Log

| Date | Change |
|------|--------|
| | Initial draft |
| 2026-11-19 | Added project summary, three MVPs (dining, shuttle, general info), optional features and draft timeline |
| 2026-11-19 | Timeline set to program phase dates: Phase 2 architecture, Phase 3 MVPs 1–2, Phase 4 MVP 3 |
