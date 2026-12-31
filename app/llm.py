import os

from dotenv import load_dotenv
from google import genai
from google.genai import errors
from app.schema_context import SCHEMA_CONTEXT


load_dotenv()


class GeminiSQLGenerator:

    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in .env")

        self.client = genai.Client(api_key=api_key)
        self.model = "gemini-2.5-flash"

    def generate_sql(self, user_question: str) -> str:

        prompt = f"""
{SCHEMA_CONTEXT}

USER QUESTION:
{user_question}

TASK:
Generate the MySQL SQL query required to answer the user's question.

Requirements:
- Return ONLY the SQL query.
- Do not use markdown code fences.
- Do not explain the query.
- Use only the tables and columns provided in the schema.
- Generate a read-only SELECT query.
- When calculating totals, use the appropriate aggregation.
- When counting orders, use COUNT(DISTINCT order_id).

SQL:
"""

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt
        )

        return response.text.strip()

def classify_gemini_error(error):

    error_text = str(error)

    if "429" in error_text or "RESOURCE_EXHAUSTED" in error_text:
        return "api_quota_error"

    if "timeout" in error_text.lower():
        return "api_timeout_error"

    if "connection" in error_text.lower():
        return "api_connection_error"

    return "api_error"