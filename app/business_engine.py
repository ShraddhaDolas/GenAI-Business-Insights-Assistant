from app.llm import GeminiSQLGenerator, classify_gemini_error
from app.sql_validator import validate_sql
from app.query_engine import execute_query
from app.insight_generator import BusinessInsightGenerator
from app.visualization import determine_visualization

SUCCESS = "success"
SQL_GENERATION_ERROR = "sql_generation_error"
SQL_VALIDATION_ERROR = "sql_validation_error"
DATABASE_ERROR = "database_error"
NO_DATA = "no_data"
INSIGHT_GENERATION_ERROR = "insight_generation_error"
API_QUOTA_ERROR = "api_quota_error"
API_TIMEOUT_ERROR = "api_timeout_error"
API_CONNECTION_ERROR = "api_connection_error"
API_ERROR = "api_error"

class BusinessInsightsEngine:

    def __init__(self):
        self.sql_generator = GeminiSQLGenerator()
        self.insight_generator = BusinessInsightGenerator()

    def ask(self, question: str):

        # 1. Generate SQL
        try:
            sql = self.sql_generator.generate_sql(question)
        except Exception as e:

            error_type = classify_gemini_error(e)

            if error_type == "api_quota_error":
                status = API_QUOTA_ERROR

            elif error_type == "api_timeout_error":
                status = API_TIMEOUT_ERROR

            elif error_type == "api_connection_error":
                status = API_CONNECTION_ERROR

            else:
                status = API_ERROR

            return {
                "question": question,
                "sql": None,
                "data": [],
                "insight": None,
                "status": status,
                "error": str(e)
            }

        # 2. Validate SQL
        is_valid, message = validate_sql(sql)

        if not is_valid:
            return {
                "question": question,
                "sql": sql,
                "data": [],
                "insight": None,
                "status": SQL_VALIDATION_ERROR,
                "error": message
            }

        # 3. Execute SQL
        try:
            results = execute_query(sql)
        except Exception as e:
            return {
                "question": question,
                "sql": sql,
                "data": [],
                "insight": None,
                "status": DATABASE_ERROR,
                "error": f"Database query failed: {str(e)}"
            }

        # 4. Handle empty results
        if not results:
            return {
                "question": question,
                "sql": sql,
                "data": [],
                "insight": "No matching data was found for this question.",
                "status": NO_DATA
            }

        # 5. Generate business insight
        try:

            insight = self.insight_generator.generate_insight(
                question,
                sql,
                results
            )

        except Exception as e:

            error_type = classify_gemini_error(e)

            if error_type == "api_quota_error":

                status = API_QUOTA_ERROR

            elif error_type == "api_timeout_error":

                status = API_TIMEOUT_ERROR

            elif error_type == "api_connection_error":

                status = API_CONNECTION_ERROR

            else:

                status = INSIGHT_GENERATION_ERROR

            return {
                "question": question,
                "sql": sql,
                "data": results,
                "insight": None,
                "status": status,
                "error": (
                    f"Unable to generate business insight: "
                    f"{str(e)}"
                )
            }
        # 6. Return structured response
        visualization = determine_visualization(
            question,
            results
        )

        return {
            "question": question,
            "sql": sql,
            "data": results,
            "insight": insight,
            "visualization": visualization,
            "status": "success"
        }
                