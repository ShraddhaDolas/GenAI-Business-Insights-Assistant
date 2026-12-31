import os
from dotenv import load_dotenv
from google import genai

from schema_context import SCHEMA_CONTEXT

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found in .env")

client = genai.Client(api_key=api_key)

user_question = "Which category has the highest total sales?"

prompt = f"""
{SCHEMA_CONTEXT}

USER QUESTION:
{user_question}

TASK:
Generate the MySQL SQL query required to answer the user's question.

Return ONLY the SQL query.
Do not include markdown.
Do not explain the query.
"""

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=prompt
)

print(response.text)