# Upwork Job Finder Agent — Project Instructions

## Project Overview
A multi-agent system that helps freelancers find, evaluate, and apply to Upwork jobs.
Built with the **agno** framework and **Gemini** (`gemini-3.5-flash`) as the LLM for all agents.

## Folder Structure
```
New Upwork Agent/
├── gemini.md               ← this file
├── memory.md               ← flat file storing the user's freelancer profile
├── requirements.txt        ← Python dependencies
├── .env                    ← API keys (GOOGLE_API_KEY)
├── main.py                 ← entry point
├── skills/                 ← reusable tool functions agents can call
└── agents/
    ├── interview_agent.py
    ├── job_search_agent.py
    ├── job_ranking_agent.py
    ├── cover_letter_agent.py
    ├── application_agent.py
    └── coordinator.py
```

## Tech Stack
- **Framework:** agno
- **Model:** Gemini via `from agno.models.google import Gemini`, model id `gemini-3.5-flash`
- **Memory:** Plain flat file (`memory.md`) read/written with Python built-in file I/O
- **Job search:** Web search using `site:upwork.com/jobs` (Upwork API not yet available)
- **API key:** `GOOGLE_API_KEY` loaded from `.env` via `python-dotenv`

## Agent Roles

### interview_agent
- Converses with the user to collect their freelancer profile:
  job title, skills, years of experience, target hourly rate,
  preferred contract type (hourly/fixed/either), preferred niches, things to avoid.
- Writes the collected profile to `memory.md`.
- Only runs if `memory.md` has no profile yet, or the user explicitly asks to update it.

### job_search_agent
- Reads profile from `memory.md`.
- Searches Upwork using web search tools with `site:upwork.com/jobs` + skill keywords.
- Returns a raw list of jobs: title, URL, budget, date posted, description.
- Does NOT talk to the user directly.

### job_ranking_agent
- Takes the user profile and raw job list as input.
- Scores each job 1–10 based on: skill match, budget alignment, client quality, red flags.
- Returns jobs ranked best to worst with brief explanations.
- Ends output with a "Top 3 to Apply To" section.
- Does NOT talk to the user directly.

### cover_letter_agent
- Takes a specific job listing + user profile from `memory.md`.
- Writes a tailored cover letter for that job.
- May ask the user 1–2 clarifying questions about tone if needed.

### application_agent
- Helps the user prepare their full application.
- Advises on: bid amount, estimated timeline, proposal talking points.
- Uses profile from `memory.md` and the job details as context.

### coordinator
- The ONLY agent the user interacts with directly.
- Reads the conversation state and decides which agent to invoke.
- Passes output from one agent as input to the next.
- Manages the overall pipeline flow.

## Rules for AI Coding Tools
- Always use `agno` — do not substitute another agent framework.
- Always use `from agno.models.google import Gemini` with model id `gemini-3.5-flash`.
- Never use the Upwork API — use web search as a substitute.
- `memory.md` is read and written with plain Python `open()` — no database, no JSON files.
- Load the API key with `python-dotenv`: `load_dotenv()` then `os.getenv("GOOGLE_API_KEY")`.
- Keep each agent in its own file under `agents/`.
- Keep reusable tool functions in `skills/`.
