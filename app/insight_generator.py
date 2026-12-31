import os

from dotenv import load_dotenv
from google import genai


load_dotenv()


class BusinessInsightGenerator:

    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY not found in .env")

        self.client = genai.Client(api_key=api_key)
        self.model = "gemini-2.5-flash"

    def generate_insight(self, question: str, sql: str, results: list) -> str:

        prompt = f"""
You are a business intelligence analyst.

The user asked:
{question}

The following SQL query was executed against the business database:

{sql}

The database returned this verified result:

{results}

Your task is to explain the result to the user.

Rules:
- Use ONLY the information contained in the database result.
- Do not invent numbers, trends, causes, or explanations.
- Do not perform additional calculations unless they are directly
  and safely derivable from the provided result.
- Clearly answer the user's question.
- Mention important numerical values when available.
- Keep the explanation concise and business-oriented.
- Do not mention SQL, databases, prompts, or internal implementation.
"""

        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt
        )

        return response.text.strip()