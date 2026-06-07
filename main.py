import os
from dotenv import load_dotenv

load_dotenv()

if not os.getenv("ANTHROPIC_API_KEY"):
    raise EnvironmentError("ANTHROPIC_API_KEY not found. Add it to your .env file.")

from agents.coordinator import coordinator

if __name__ == "__main__":
    print("Upwork Job Finder — type 'quit' to exit.\n")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in ("quit", "exit"):
            print("Goodbye!")
            break
        if not user_input:
            continue
        coordinator.print_response(user_input, stream=True)
