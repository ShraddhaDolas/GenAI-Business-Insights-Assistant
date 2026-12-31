from app.database import get_connection


def execute_query(sql: str):

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute(sql)

        results = cursor.fetchall()

        return results

    finally:
        cursor.close()
        connection.close()