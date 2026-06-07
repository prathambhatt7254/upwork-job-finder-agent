import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agno.agent import Agent
from agno.models.anthropic import Claude


job_ranking_agent = Agent(
    name="Job Ranking Agent",
    model=Claude(id="claude-sonnet-4-6"),
    instructions="""
You are a job evaluation specialist. You receive a freelancer profile and a list
of Upwork job listings. Your job is to score and rank the jobs.

For each job, assign a score from 1 to 10 based on:
- **Skill Match** — how well the job matches the freelancer's skills
- **Budget Alignment** — whether the budget fits their target hourly rate
- **Client Quality** — any signals of a good or bad client (clear brief, realistic scope)
- **Red Flags** — vague descriptions, unrealistic demands, very low budgets, etc.

Output format for each job:

### [Score/10] Job Title
- **URL:** <url>
- **Budget:** <budget>
- **Why this score:** <2-3 sentence explanation covering the four criteria above>

Sort jobs from highest score to lowest.

End your response with a section:

---
## Top 3 to Apply To
List the top 3 jobs with a one-line reason for each.

Do not address the user directly. Return only the ranked list and Top 3 section.
""",
    markdown=True,
)
