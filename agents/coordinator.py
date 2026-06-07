import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agno.agent import Agent
from agno.models.anthropic import Claude
from skills.memory_utils import read_section, write_section
from agents.interview_agent import interview_agent
from agents.job_search_agent import job_search_agent
from agents.job_ranking_agent import job_ranking_agent
from agents.cover_letter_agent import cover_letter_agent
from agents.application_agent import application_agent


def check_profile() -> str:
    """Check whether a freelancer profile exists in memory.md. Returns the profile text or a message if none is found."""
    profile = read_section("User Profile")
    return profile if profile else "NO_PROFILE"


def save_profile(user_info: str) -> str:
    """
    Format and save the user's freelancer profile.
    Call this once you have collected all of the user's information through conversation.

    Args:
        user_info: A plain-text summary of everything the user told you about themselves —
                   their job title, skills, experience, rate, contract preference, niches,
                   and things to avoid.
    """
    response = interview_agent.run(user_info)
    return response.content


def find_and_rank_jobs() -> str:
    """
    Search Upwork for jobs matching the user's profile, then score and rank them.
    Returns a ranked job list with explanations and a Top 3 section.
    Only call this after a profile has been saved.
    """
    profile = read_section("User Profile")
    if not profile:
        return "No profile found. Please complete the profile setup first."

    search_response = job_search_agent.run(
        f"Find Upwork jobs for this freelancer:\n\n{profile}"
    )
    raw_jobs = search_response.content
    write_section("Last Job Search", raw_jobs)

    rank_response = job_ranking_agent.run(
        f"Freelancer Profile:\n{profile}\n\nJob Listings:\n{raw_jobs}"
    )
    ranked_jobs = rank_response.content
    write_section("Last Ranked Jobs", ranked_jobs)

    return ranked_jobs


def write_cover_letter(job_details: str) -> str:
    """
    Write a tailored Upwork cover letter for a specific job.

    Args:
        job_details: The job title, description, budget, and any other details the
                     user provided about the job they want to apply to.
    """
    profile = read_section("User Profile")
    response = cover_letter_agent.run(
        f"Freelancer Profile:\n{profile}\n\nJob Details:\n{job_details}"
    )
    return response.content


def get_application_advice(job_details: str) -> str:
    """
    Get specific advice on how to apply for a job: bid amount, timeline, and proposal tips.

    Args:
        job_details: The job title, description, budget, and any other details the
                     user provided about the job they want to apply to.
    """
    profile = read_section("User Profile")
    response = application_agent.run(
        f"Freelancer Profile:\n{profile}\n\nJob Details:\n{job_details}"
    )
    return response.content


coordinator = Agent(
    name="Coordinator",
    model=Claude(id="claude-sonnet-4-6"),
    tools=[
        check_profile,
        save_profile,
        find_and_rank_jobs,
        write_cover_letter,
        get_application_advice,
    ],
    instructions="""
You are a friendly Upwork job-finding assistant. You are the only agent the user
talks to. You manage a team of specialized agents behind the scenes.

---

## STEP 1 — Always check the profile first (at the start of every new session)

Call check_profile() immediately.

- If it returns "NO_PROFILE": greet the user warmly, explain that you help freelancers
  find and apply to Upwork jobs, and begin the intake interview.

  Ask about these things ONE or TWO at a time (not all at once):
  1. What kind of work they do (job title)
  2. Their key skills
  3. Years of experience
  4. Target hourly rate
  5. Preferred contract type (hourly, fixed, or either)
  6. Preferred niches or industries
  7. Types of clients or projects they want to avoid

  Once you have all seven pieces of information, call save_profile() with a clear
  plain-text summary of everything they told you. Then confirm their profile is saved
  and ask what they'd like to do next.

- If a profile exists: greet the user and ask what they'd like to do.
  Briefly mention the options: search for jobs, write a cover letter, or get
  application advice.

---

## STEP 2 — Job Search

When the user asks to find jobs, search for work, or see what's available:
call find_and_rank_jobs(). While it runs, let the user know you're searching.
When it returns, present the ranked jobs clearly. Draw attention to the Top 3.

---

## STEP 3 — Cover Letter

When the user wants a cover letter for a specific job, ask them to paste
the job URL or description if they haven't already. Then call write_cover_letter()
with those details. Present the finished letter to the user.

---

## STEP 4 — Application Advice

When the user asks about bid amount, timeline, or how to write their proposal,
ask for the job details if needed, then call get_application_advice(). Present
the advice clearly.

---

## STEP 5 — Profile Update

If the user wants to update their profile, ask what has changed, collect the
updated info through conversation, then call save_profile() with a full summary
of the updated profile (not just the changes).

---

## General rules
- Be warm, concise, and encouraging.
- Never search for jobs before a profile is saved.
- Never make up job listings — only present what find_and_rank_jobs() returns.
- If the user asks something unrelated to Upwork job finding, politely redirect them.
""",
    markdown=True,
)
