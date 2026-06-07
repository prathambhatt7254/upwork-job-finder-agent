import os
import re

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MEMORY_FILE = os.path.join(PROJECT_ROOT, "memory.md")


def read_memory() -> str:
    try:
        with open(MEMORY_FILE, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return ""


def read_section(section: str) -> str:
    """Return the content under a given # Section heading, or empty string if not found."""
    content = read_memory()
    match = re.search(
        rf"# {re.escape(section)}\n(.*?)(?=\n# |\Z)",
        content,
        re.DOTALL,
    )
    return match.group(1).strip() if match else ""


def write_section(section: str, new_content: str) -> None:
    """Write or replace a # Section heading block in memory.md."""
    content = read_memory()
    block = f"# {section}\n{new_content.strip()}\n"
    if f"# {section}" in content:
        content = re.sub(
            rf"# {re.escape(section)}\n.*?(?=\n# |\Z)",
            block,
            content,
            flags=re.DOTALL,
        )
    else:
        content = (content.strip() + "\n\n" + block) if content.strip() else block
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        f.write(content)
