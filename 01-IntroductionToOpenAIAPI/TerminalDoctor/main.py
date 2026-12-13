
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



def main():

    messages = []

    print("=" * 50)
    print("          TERMINAL DOCTOR")
    print("=" * 50)

    print("\nPaste your terminal error or ask a question.")
    print("Type 'exit' or 'quit' to close.")

    while True:

        try:
            user_input = input("\nYou: ").strip()

            if user_input.lower() in ["exit", "quit"]:
                print("\nTerminalDoctor: Goodbye!")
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

            print(f"\n{reply}")

            messages.append(
                types.Content(
                    role="model",
                    parts=[types.Part(text=reply)]
                )
            )

        except KeyboardInterrupt:
            print("\nTerminalDoctor: Goodbye!")
            break

        except Exception as e:
            print(f"\nError: {e}")
            break


if __name__ == "__main__":
    main()

