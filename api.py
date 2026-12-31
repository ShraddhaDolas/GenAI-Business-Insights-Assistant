from typing import Any

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.business_engine import BusinessInsightsEngine
from app.test_cases import TEST_CASES
from app.visualization import determine_visualization


# =========================================
# CONFIGURATION
# =========================================

DEVELOPMENT_MODE = True
# True  -> predefined test cases
# False -> Gemini + MySQL


# =========================================
# CREATE API APPLICATION
# =========================================

app = FastAPI(
    title="Business Insights API",
    description="Natural language business analytics API",
    version="1.0.0"
)


# =========================================
# BUSINESS ENGINE
# =========================================

engine = BusinessInsightsEngine()


# =========================================
# REQUEST MODEL
# =========================================

class QuestionRequest(BaseModel):

    question: str


# =========================================
# RESPONSE MODEL
# =========================================

class BusinessInsightsResponse(BaseModel):

    question: str
    sql: str | None
    data: list[dict[str, Any]]
    insight: str | None
    visualization: dict[str, Any] | None = None
    status: str
    error: str | None = None


# =========================================
# DEVELOPMENT RESULT
# =========================================

def get_demo_result(question: str):

    question_clean = question.strip().lower()

    for test_case in TEST_CASES.values():

        if question_clean == test_case["question"].lower():

            result = {
                **test_case,
                "question": question
            }

            result["visualization"] = determine_visualization(
                question,
                result["data"]
            )

            return result

    return {
        "question": question,
        "sql": None,
        "data": [],
        "insight": (
            "This question is not available in development mode. "
            "Try one of the predefined test questions."
        ),
        "visualization": None,
        "status": "no_data",
        "error": None
    }


# =========================================
# HEALTH CHECK
# =========================================

@app.get("/")
def root():

    return {
        "message": "Business Insights API is running",
        "status": "healthy"
    }


# =========================================
# ASK BUSINESS QUESTION
# =========================================

@app.post(
    "/ask",
    response_model=BusinessInsightsResponse
)
def ask_question(request: QuestionRequest):

    question = request.question.strip()

    if not question:

        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty."
        )

    # -------------------------------------
    # DEVELOPMENT MODE
    # -------------------------------------

    if DEVELOPMENT_MODE:

        result = get_demo_result(question)

    # -------------------------------------
    # PRODUCTION MODE
    # -------------------------------------

    else:

        result = engine.ask(question)

        # Business engine currently generates
        # visualization metadata separately.
        if (
            result.get("status") == "success"
            and result.get("data")
            and not result.get("visualization")
        ):

            result["visualization"] = determine_visualization(
                question,
                result["data"]
            )

    return result