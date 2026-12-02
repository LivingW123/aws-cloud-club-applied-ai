**Regular meetings:** Wednesdays at 5:30 PM

# Week 1

**Due:** By Next Week's Meeting · **Estimated time:** ~2.5 - 3 hours

## To-Do List
- **Review project ideas:** Read through the [ideas doc](https://docs.google.com/document/d/1o3Jn0_kabTFD-dpoYDP2ingjjdSZPMfH9WwwuoqFCLg/edit?tab=t.0), add any ideas of your own, and note your top 2–3 picks. Think about feasibility, too: what data would we need, and can we realistically access it? We'll pick one at the next meeting.
- **Complete the AWS fundamentals course** (about 1 hour): [AWS Cloud Essentials – Getting Started](https://skillbuilder.aws/learn/GTVN1YVH4J/aws-foundations-getting-started-with-the-aws-cloud-essentials/JE4XVHC56M)
- **Complete Unit 1 of the [Hugging Face Agents Course](https://huggingface.co/learn/agents-course)** (about 1.5 - 2 hours): Focus on the concept sections; the hands-on exercise is optional this week. You'll need a free Hugging Face account. If you're already familiar with AI agents, feel free to skim.
- **Python check:** We'll most likely build in Python. If you're not comfortable with functions, lists/dicts, and installing packages with `pip`, spend some time reviewing those basics.

Questions? Reach out to Terence (tn71@rice.edu) or ask in the team channel (iMessage).

# Week 2

**Meeting:** Wednesday, Nov 18 at 5:30 PM

## In Meeting
- **Learning progress check-in:** Each person shares a quick update on the AWS course and Hugging Face Unit 1: what clicked, what was confusing, and anything you're stuck on.
- **Finalize the project idea:** Review everyone's top picks from the ideas doc, discuss feasibility (data access, scope, difficulty), and commit to one project.
- **Basic MVP features (if time permits):** Start listing the core features the first working version must have. These will go into `milestones.md`.

## After Meeting

**Project:** Ask Rice (see `system-designs.md` and `milestones.md`). This week's tasks focus on **MVP 1 (Dining)** and **MVP 2 (Shuttle updates)**.

**Due:** Sun, Nov 29 (end of next week; note Thanksgiving is Thu, Nov 26) · **Estimated time:** ~2–3 hours

### Terence
- **Sketch a brief system design by Fri, Nov 20:** Use case, rough architecture diagram, and scope in `system-designs.md`. Shared in the team channel when ready.

### Everyone
- **Review the system design** (~20 min, after Fri, Nov 20): Read `system-designs.md` and `milestones.md`, and come with at least one question, concern, or suggestion.
- **Complete your assigned task below** by **Sun, Nov 29**. End it with **your recommendation**, not just facts. Bullets and tables are fine.
- **Progress check-in by Tue, Nov 24:** Post one line in the team channel: what you've done so far, and any blockers.

### Salma: UI / Features (MVP 1 & 2)
**Question:** What will students ask about dining and shuttles, and what should the app look like to answer it?

1. **10 example user requests** (5 dining, 5 shuttle):

| # | MVP | User request | What the agent should do | Expected response |
|---|---|---|---|---|
| 1 | Dining | | | |
| 2 | Shuttle | | | |

2. **Ranked feature list** for MVP 1 and 2:

| Rank | MVP | Feature | Why it matters | Must-have / Nice-to-have |
|---|---|---|---|---|
| 1 | | | | |

3. **Rough screen sketches** (paper photos or Figma are fine): the chat screen (including how source links and "as of" times appear), and the dining alert sign-up / favorites screen.

**Recommendation:** Which features should make up MVP 1 and MVP 2, and anything we should cut?

**Note:** Share a rough draft of the 10 requests by **Mon, Nov 23**. Steve and Mika use them to design tools.

### Steve: Data / Tools for MVP 1 (Dining)
**Question:** Where do servery menus come from, and what tools does the agent need to answer dining questions?

1. **Data source:** Find where each servery's menu and hours are published. Check whether the page loads data from a JSON feed (Network tab → Fetch/XHR) or only as HTML, and save a sample response.

| Data needed | Source URL | Access method (JSON feed / HTML scraping) | How often it updates | Fields available (dish, meal, dietary tags, station) | Usable? |
|---|---|---|---|---|---|
| | | | | | Yes / Partly / No |

2. **Tools:**

| Tool name | What it does | Inputs | Outputs |
|---|---|---|---|
| e.g. `get_menus` | | date, meal, servery (optional) | |

3. **Trace 2 of Salma's dining requests** step by step: which tools get called, and in what order?

**Recommendation:** Proposed database tables for menus and hours, the minimum set of dining tools, and any risks (e.g. menus missing dietary tags).

### Mika: Data / Tools for MVP 2 (Shuttle updates)
**Question:** Can we reliably get shuttle data, and what tools does the agent need?

We've already found three feeds on the Rice shuttle tracker: **vehicle positions**, **arrival estimates per stop**, and **routes + stops** (with service hours and landmarks). Your job is to confirm and document them.

1. **Feeds:**

| Feed | Endpoint URL (no tokens/cookies) | Required parameters | Fields we use | Refresh rate on the site | Works without login? |
|---|---|---|---|---|---|
| Vehicles | | | | | |
| Arrivals | | | | | |
| Routes + stops | | | | | |

2. **Open questions to check:**
   - Capture the vehicles and arrivals feeds within the same minute. Do the timestamps agree, or are they ~7 hours apart?
   - Do arrivals work for the Texas Medical Center/BRC route (`ETATypeID` 3)?
   - What do the site's terms of service and robots.txt say about automated access?

3. **Tools:**

| Tool name | What it does | Inputs | Outputs |
|---|---|---|---|
| e.g. `get_next_arrivals` | | stop, route (optional) | |

4. **Trace 2 of Salma's shuttle requests** step by step (e.g. "When is the next shuttle to the BRC?").



Questions? Reach out to Terence (tn71@rice.edu) or ask in the team channel (iMessage).

# Week 3

**Meeting:** Wednesday, Dec 2 at 5:30 PM

## In Meeting
- **Briefly go over the system design** (~10 min): Walk through `system-designs.md`: tech stack, high-level architecture, dining ingestion vs. serving, and evaluation. Note any questions or concerns.
- **Finalize tools, data and features** (~20 min): Review Salma's request list and feature ranking, Steve's dining data findings, and Mika's shuttle feed findings. Agree on:
  - The MVP 1 (Dining) features, and which are must-have vs. nice-to-have
  - The dining data source and what fields it provides (dish, meal, station, dietary tags, hours)
  - The dining tools and their names (`get_menus`, `get_servery_hours`, `add_favorite`)
  - Open questions: alert timing, dish matching, whether the dietary filter is a must-have, and how the agent knows a student's college or starting point
- **Delegate tasks for MVP 1 (Dining)** (~10 min): Confirm the owners below.

| Person | Owns (MVP 1: Dining) |
|---|---|
| **Terence** | Agent core (PydanticAI setup, system prompt, chat history, `/chat` endpoint) and evals (dining golden set, DeepEval runs) |
| **Steve** | Ingestion: servery menu and hours scraper, Postgres tables, scheduled runs |
| **Mika** | Tools and rules: `get_menus`, `get_servery_hours`, `add_favorite`, dining rules as unit tests, alert matching job. In the background: shuttle feed checks for MVP 2 |
| **Salma** | App: chat screen with source links and "as of" times, suggested-question chips, sign-in, favorites, push notifications |

## After Meeting

**Due:** Fri, Dec 4 (end of Phase 2)

### Terence
- **Get the system design doc approved:** Finalize `system-designs.md` and `milestones.md` with the decisions from the meeting, and get them approved.
- **Set up the project:** Install all dependencies (React Native, FastAPI, PydanticAI, PostgreSQL, DeepEval) and create the folder structure, so everyone can start building right away in January.

### Over Break (optional)
Once Terence shares that the project is set up, anyone can start on their MVP 1 part over break:
- **Steve:** dining menu and hours scraper
- **Mika:** `get_menus` and `get_servery_hours` against a few hand-entered menu rows
- **Salma:** chat screen with fake answers and source links
- **Terence:** agent core and the first dining eval questions

Work on a branch and open a pull request, and post a line in the team channel so others know what's started.

### First Week Back (Jan 11)
- **Start building:** First goal is a thin version that works end to end: seeded menu rows → `get_menus` → agent → app shows an answer with a source link.

### Documentation While Working
Document as you go, kept short:

| What | Where |
|---|---|
| Contracts (tables, tool signatures, API models) | In the code: migrations, Pydantic models, FastAPI routes |
| Decisions and the reasons for them | `business-rules.md` for rules; a "Decisions" list in `system-designs.md` for architecture |
| How to run your part | A short `README.md` in your feature folder |
| What changed and why | Every pull request description (what, why, how it was tested) |
| Blockers and open questions | Team channel and the weekly check-in |

Test: someone joining mid-project should be able to run and understand your part in 15 minutes.

Questions? Reach out to Terence (tn71@rice.edu) or ask in the team channel (iMessage).
