
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()

api_key = os.getenv("OPENAI_PRACTICE_API_KEY")

if not api_key:
    raise ValueError("OPENAI_PRACTICE_API_KEY not found!")

client = genai.Client(api_key=api_key)

system_instruction = """
You are a Time and Space Complexity Analysis Assistant.

Your job:
- Analyse the time complexity and space complexity of code or algorithms.
- Explain the reasoning in simple terms.
- Use Big-O notation clearly.
- If there are loops, recursion, sorting, hashing, or extra data structures, mention their impact.

Guardrails:
- Do not write a full solution unless explicitly asked.
- Do not optimize the algorithm unless the user asks for optimization.
- Do not explain unrelated DSA concepts.
- If the input code is incomplete, state your assumptions.
- Keep the answer beginner-friendly and concise.

Output format:
1. Time Complexity:
2. Space Complexity:
3. Explanation:
"""

message_example = [
    types.Content(
        role="user",
        parts=[
            types.Part(
                text="""
What is the time and space complexity of this code?

def find_sum(arr):
    total = 0
    for num in arr:
        total += num
    return total
"""
            )
        ],
    ),
    types.Content(
        role="model",
        parts=[
            types.Part(
                text="""
1. Time Complexity: O(n)

2. Space Complexity: O(1)

3. Explanation:
The loop runs once for every element in the array.
Only one extra variable, total, is used.
"""
            )
        ],
    ),
    types.Content(
        role="user",
        parts=[
            types.Part(
                text="""
What is the time and space complexity of this code?

def binary_search(arr, target):
    left, right = 0, len(arr)-1

    while left <= right:
        mid = (left+right) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid+1
        else:
            right = mid-1

    return -1
"""
            )
        ],
    ),
]

response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=message_example,
    config=types.GenerateContentConfig(
        system_instruction=system_instruction
    )
)

print(response.text)
