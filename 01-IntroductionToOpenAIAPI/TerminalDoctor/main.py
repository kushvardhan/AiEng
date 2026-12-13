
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

    print("=" * 50)
    print("          TERMINAL DOCTOR")
    print("=" * 50)

    error = input("\nPaste your terminal error:\n\n")

    if not error.strip():
        print("Please provide an error.")
        return

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=error,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT
        )
    )

    print(f"\n{response.text}")


if __name__ == "__main__":
    main()
