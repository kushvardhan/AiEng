
import os
import sys

from google import genai
from google.genai import types
from dotenv import load_dotenv

from system_prompt import SYSTEM_PROMPT

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Error: GEMINI_API_KEY not found in .env file!")
    sys.exit(1)

try:
    client = genai.Client(api_key=api_key)
except Exception as e:
    print(f"Error creating Gemini client: {e}")
    sys.exit(1)


def main():
    messages = []

    print("-" * 50)
    print("TaskBuddy: Hey There! What's on your mind?")
    print("           Dump your tasks here, and I'll organize them for you!")
    print("-" * 50)

    while True:
        try:
            user_input = input("\nYou: ").strip()

            if user_input.lower() in ["exit", "quit"]:
                print("\nTaskBuddy: Goodbye!")
                break

            if not user_input:
                continue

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

            print(f"\nTaskBuddy: {reply}")

            messages.append(
                types.Content(
                    role="model",
                    parts=[types.Part(text=reply)]
                )
            )

        except KeyboardInterrupt:
            print("\nTaskBuddy: Goodbye!")
            break

        except Exception as e:
            print(f"\nAn error occurred: {e}")
            break


if __name__ == "__main__":
    main()

