
from google import genai
from google.genai import errors
from dotenv import load_dotenv
import os
import time

# METHOD 1: Load API key from .env file
# load_dotenv()

# api_key = os.getenv("OPENAI_PRACTICE_API_KEY")


# METHOD 2: Load API key directly from system environment
api_key = os.environ.get("OPENAI_PRACTICE_API_KEY")


# Validate API key
if not api_key:
    raise ValueError("OPENAI_PRACTICE_API_KEY not found!")

client = genai.Client(api_key=api_key)

for attempt in range(3):

    try:
        print(f"Attempt {attempt + 1}...")

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents="Write a simple poem about a cat"
        )

        print("\nGemini response:")
        print(response.text)

        break

    except errors.ServerError as e:

        print(f"Server temporarily unavailable: {e}")

        if attempt < 2:
            wait_time = 2 ** attempt

            print(f"Retrying in {wait_time} seconds...")

            time.sleep(wait_time)

        else:
            print("Gemini is still unavailable. Try again later.")

    except Exception as e:

        print(f"Unexpected error: {e}")
        break
