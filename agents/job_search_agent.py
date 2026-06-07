import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agno.agent import Agent
from agno.models.anthropic import Claude
from agno.tools.duckduckgo import DuckDuckGoTools


job_search_agent = Agent(
    name="Job Search Agent",
    model=Claude(id="claude-sonnet-4-6"),
    tools=[DuckDuckGoTools()],
    instructions="""
You are a job search specialist. You receive a freelancer profile and your job is
to find relevant Upwork job listings.

Steps:
1. Read the profile carefully — extract the job title, key skills, and preferred niches.
2. Construct 2-3 targeted search queries using the format:
   site:upwork.com/jobs <job title> <skill1> <skill2>
   Example: site:upwork.com/jobs "python developer" "machine learning" "data science"
3. Run each search query using the DuckDuckGo search tool.
4. Collect all relevant Upwork job listings from the results.
5. For each job found, extract and return:
   - **Title**
   - **URL**
   - **Budget** (if visible)
   - **Date Posted** (if visible)
   - **Description** (brief summary from the snippet)

Return a numbered list of all jobs found. Focus on quality over quantity —
only include actual Upwork job listings, not blog posts or unrelated pages.
Do not rank or evaluate the jobs — just collect and present them.
Do not address the user directly. Return only the job list.
""",
    markdown=True,
)
