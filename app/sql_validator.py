
import re


ALLOWED_TABLES = {
    "sales_fact",
    "customers",
    "products",
    "regions"
}

FORBIDDEN_KEYWORDS = {
    "INSERT",
    "UPDATE",
    "DELETE",
    "DROP",
    "ALTER",
    "TRUNCATE",
    "CREATE",
    "REPLACE",
    "GRANT",
    "REVOKE"
}


def validate_sql(sql: str) -> tuple[bool, str]:

    # Remove leading/trailing whitespace
    sql = sql.strip()

    if not sql:
        return False, "SQL query is empty."

    # Remove markdown code fences if Gemini accidentally returns them
    sql = re.sub(r"^```sql\s*", "", sql, flags=re.IGNORECASE)
    sql = re.sub(r"^```\s*", "", sql)
    sql = re.sub(r"\s*```$", "", sql)

    sql = sql.strip()

    # Rule 1: Query must start with SELECT
    if not re.match(r"^SELECT\b", sql, re.IGNORECASE):
        return False, "Only SELECT queries are allowed."

    # Rule 2: Reject multiple SQL statements
    statements = [statement.strip() for statement in sql.split(";") if statement.strip()]

    if len(statements) > 1:
        return False, "Multiple SQL statements are not allowed."

    # Rule 3: Reject dangerous keywords
    sql_upper = sql.upper()

    for keyword in FORBIDDEN_KEYWORDS:
        if re.search(rf"\b{keyword}\b", sql_upper):
            return False, f"Forbidden SQL keyword detected: {keyword}"

    # Rule 4: Check referenced tables
    table_matches = re.findall(
        r"\b(?:FROM|JOIN)\s+([A-Za-z_][A-Za-z0-9_]*)",
        sql,
        flags=re.IGNORECASE
    )

    for table in table_matches:
        if table.lower() not in ALLOWED_TABLES:
            return False, f"Unauthorized table detected: {table}"

    return True, "SQL query passed validation."