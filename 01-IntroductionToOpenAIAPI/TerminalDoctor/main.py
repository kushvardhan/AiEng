
import os
import sys

from google import genai
from google.genai import types
from dotenv import load_dotenv

from system_prompt import SYSTEM_PROMPT

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("GEMINI_API_KEY missing!")
    sys.exit(1)

client = genai.Client(api_key=api_key)

messages = []


def show_help():
    print("""
Available Commands:

help     - Show available commands
clear    - Clear conversation history
exit     - Exit TerminalDoctor

You can provide:
- Python errors
- Terminal errors
- Python tracebacks
- Code snippets
- Linux/macOS command errors
""")


def analyze_error(user_input):
    messages.append(
        types.Content(
            role="user",
            parts=[types.Part(text=user_input)]
        )
    )

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=messages,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT
        )
    )

    reply = response.text

    if not reply:
        print("\nTerminalDoctor: Unable to generate a response.")
        messages.pop()
        return

    print(f"\nTerminalDoctor:\n{reply}")

    messages.append(
        types.Content(
            role="model",
            parts=[types.Part(text=reply)]
        )
    )


def main():
    print("=" * 55)
    print("              TERMINAL DOCTOR")
    print("=" * 55)

    print("\nYour personal AI debugging assistant.")
    print("Type 'help' to see available commands.")

    while True:
        try:
            user_input = input("\nYou: ").strip()

            if not user_input:
                continue

            command = user_input.lower()

            if command in ["exit", "quit"]:
                print("\nTerminalDoctor: Goodbye!")
                break

            elif command == "help":
                show_help()
                continue

            elif command == "clear":
                messages.clear()
                print("\nConversation history cleared!")
                continue

            print("\nTerminalDoctor: Analyzing...")

            analyze_error(user_input)

        except KeyboardInterrupt:
            print("\nTerminalDoctor: Goodbye!")
            break

        except Exception as e:
            print(f"\nError: {e}")


if __name__ == "__main__":
    main()
