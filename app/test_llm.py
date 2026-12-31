from llm import GeminiSQLGenerator


generator = GeminiSQLGenerator()

question = "Which category has the highest total sales?"

sql = generator.generate_sql(question)

print("Generated SQL:")
print(sql)