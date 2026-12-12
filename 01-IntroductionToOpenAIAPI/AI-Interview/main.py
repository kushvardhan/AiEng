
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

print("=" * 50)
print("       AI INTERVIEW SIMULATOR")
print("=" * 50)

while True:
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=messages if messages else "Start the interview.",
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT
            )
        )

        reply = response.text

        print(f"\nInterviewer: {reply}")

        messages.append(
            types.Content(
                role="model",
                parts=[types.Part(text=reply)]
            )
        )

        user_input = input("\nYou: ").strip()

        if user_input.lower() in ["exit", "quit"]:
            print("Interview ended. Goodbye!")
            break

        if not user_input:
            continue

        messages.append(
            types.Content(
                role="user",
                parts=[types.Part(text=user_input)]
            )
        )

    except KeyboardInterrupt:
        print("\nGoodbye!")
        break

    except Exception as e:
        print(f"\nError: {e}")
        break
