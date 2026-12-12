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


def start_interview():
    messages = []
    print("=" * 50)
    print(" AI INTERVIEW SIMULATOR")
    print("=" * 50)

    role = input("\nEnter interview role: ").strip()
    if not role:
        role = "Python Developer"

    difficulty = input(
        "Difficulty (Beginner/Intermediate/Advanced): "
    ).strip()
    if not difficulty:
        difficulty = "Intermediate"

    try:
        question_count = int(
            input("Number of questions (default 10): ") or 10
        )
        if question_count < 1:
            raise ValueError("Question count must be positive.")
    except ValueError as e:
        print(f"Invalid input: {e}")
        return

    config_prompt = f"""
Interview role: {role}
Difficulty: {difficulty}
Number of main questions: {question_count}
Start the interview. Introduce yourself briefly and ask the first question.
"""

    messages.append(
        types.Content(
            role="user",
            parts=[types.Part(text=config_prompt)]
        )
    )

    while True:
        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=messages,
                config=types.GenerateContentConfig(
                    system_instruction=SYSTEM_PROMPT
                )
            )
            reply = response.text or ""
            print(f"\nInterviewer:\n{reply}")

            messages.append(
                types.Content(
                    role="model",
                    parts=[types.Part(text=reply)]
                )
            )

            if "INTERVIEW_COMPLETE" in reply:
                print("\nInterview completed!")
                break

            while True:
                user_input = input("\nYou: ").strip()
                if user_input.lower() in ["exit", "quit"]:
                    print("\nInterview ended.")
                    return
                if user_input:
                    break
                print("Please enter an answer.")

            messages.append(
                types.Content(
                    role="user",
                    parts=[types.Part(text=user_input)]
                )
            )

        except KeyboardInterrupt:
            print("\nInterview interrupted.")
            break
        except Exception as e:
            print(f"\nError: {e}")
            break


if __name__ == "__main__":
    start_interview()
