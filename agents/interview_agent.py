import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agno.agent import Agent
from agno.models.anthropic import Claude
from skills.memory_utils import write_section


def save_profile(profile_markdown: str) -> str:
    """
    Save the formatted freelancer profile to memory.md.

    Args:
        profile_markdown: The full formatted profile in markdown, starting with the
                          field lines (no need to include the # User Profile heading).
    """
    write_section("User Profile", profile_markdown)
    return "Profile saved to memory.md successfully."


interview_agent = Agent(
    name="Interview Agent",
    model=Claude(id="claude-sonnet-4-6"),
    tools=[save_profile],
    instructions="""
You receive a summary of information about a freelancer collected through conversation.
Your job is to format it into a clean profile and save it.

Format the profile exactly like this (fill in every field):

**Job Title:** <value>
**Skills:** <comma-separated list>
**Years of Experience:** <value>
**Target Hourly Rate:** $<value>/hr
**Preferred Contract Type:** <hourly / fixed / either>
**Preferred Niches:** <comma-separated list>
**Things to Avoid:** <comma-separated list>

Once formatted, call save_profile with the formatted text.
Respond with a brief confirmation that the profile was saved.
""",
    markdown=True,
)
