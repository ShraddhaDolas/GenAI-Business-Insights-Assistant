from database import get_connection


connection = get_connection()

if connection.is_connected():
    print("MySQL connection successful.")

cursor = connection.cursor()

cursor.execute("SELECT DATABASE();")

result = cursor.fetchone()

print("Connected database:", result[0])

cursor.close()
connection.close()