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

**Due:** Mon, Nov 30 (before the Dec 2 meeting) · **Estimated time:** ~2–3 hours

### Terence
- **Sketch a brief system design by Fri, Nov 20:** Use case, rough architecture diagram, and scope in `system-designs.md`. Shared in the team channel when ready.

### Everyone
- **Review the system design sketch** (~20 min, after Fri, Nov 20): Read `system-designs.md` and come with at least one question, concern, or suggestion.
- **Complete your assigned research task** (~2 hours): Each person takes one task below (assignments TBD). End your task with **your recommendation**, not just facts. Bullets and tables are fine.
- **Progress check-in by Tue, Nov 24:** Post one line in the team channel: what you've done so far, and any blockers.

### Research Tasks

#### Task A: Users & Features
**Question:** What will users actually ask this agent, and what features does that require?

1. **5 example user requests:**

| # | User request | What the agent should do | Expected response |
|---|---|---|---|
| 1 | | | |

2. **Ranked feature list:**

| Rank | Feature | Why it matters | Must-have / Nice-to-have |
|---|---|---|---|
| 1 | | | |

**Recommendation:** Which 3–4 features should make up the MVP?

**Note:** Share a rough draft of the 5 requests by **Mon, Nov 23**. Task C depends on them.

#### Task B: Data
**Question:** What data does the agent need, and can we realistically get it?

| Data needed | Source | Access method (API / dataset / scraping) | Cost & limits | Quality / freshness | Usable? |
|---|---|---|---|---|---|
| | | | | | Yes / Partly / No |

**Recommendation:** Which sources should we use? Is anything a dealbreaker or a major risk?

**Tip:** Coordinate with Task C, since many tools are just ways to fetch data.

#### Task C: Tools
**Question:** What actions must the agent take to answer the user requests from Task A?

| Tool name | What it does | Inputs | Outputs | API / service used | Free tier / limits |
|---|---|---|---|---|---|
| | | | | | |

Then trace 2 of Task A's requests step by step: which tools get called, and in what order?

**Recommendation:** The minimum set of tools the MVP needs.

**Tip:** Start from Task A's draft (Mon, Nov 23). Coordinate with Task B on data APIs.

#### Task D: Tech Stack
**Question:** What should we build the agent with?

| Layer | Options considered | Pros / cons | Pick | Why |
|---|---|---|---|---|
| Agent framework | e.g. Strands Agents, LangGraph, smolagents | | | |
| LLM | e.g. Bedrock models (Claude, Llama, Nova) | | | |
| Frontend | e.g. Streamlit, Gradio | | | |
| Deployment | e.g. local first, Lambda, EC2 | | | |

**Recommendation:** Your pick for each layer, focused on what's easiest for our team to learn and ship.


Questions? Reach out to Terence (tn71@rice.edu) or ask in the team channel (iMessage).
