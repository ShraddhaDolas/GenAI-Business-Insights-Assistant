from business_engine import BusinessInsightsEngine


engine = BusinessInsightsEngine()


question = "Which category has the highest total sales?"

result = engine.ask(question)


print("\nStatus:")
print(result["status"])

print("\nQuestion:")
print(result["question"])

print("\nGenerated SQL:")
print(result["sql"])

print("\nDatabase Result:")
for row in result["data"]:
    print(row)

print("\nBusiness Insight:")
print(result["insight"])