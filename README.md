# Upwork Job Finder Agent

A multi-agent system that helps freelancers find, evaluate, and apply to Upwork jobs.
Built with the [agno](https://github.com/agno-agi/agno) framework and Claude (`claude-sonnet-4-6`) as the LLM.

## What it does

- Interviews you to build a freelancer profile (skills, rate, niches, etc.)
- Searches the web for relevant Upwork job listings
- Scores and ranks jobs by skill match, budget, and client quality
- Writes tailored cover letters for specific jobs
- Gives advice on bid amount, timeline, and proposal talking points

## Agents

| Agent | Role |
|---|---|
| `coordinator` | The only agent you talk to directly — routes everything else |
| `interview_agent` | Collects and saves your freelancer profile |
| `job_search_agent` | Searches Upwork listings via web search |
| `job_ranking_agent` | Scores and ranks job listings against your profile |
| `cover_letter_agent` | Writes tailored cover letters |
| `application_agent` | Advises on bid, timeline, and proposal strategy |

## Setup

1. Clone the repo and create a virtual environment:
   ```
   python -m venv venv
   venv\Scripts\activate
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the project root with your Anthropic API key:
   ```
   ANTHROPIC_API_KEY=your-key-here
   ```

## Running it

**Terminal chat:**
```
python main.py
```

**Web UI (Streamlit):**
```
streamlit run streamlit_app.py
```

## Notes

- Your freelancer profile is stored locally in `memory.md` (not committed to git — it contains personal info).
- Job search uses `site:upwork.com/jobs` web search since the official Upwork API isn't used.