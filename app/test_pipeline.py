from app.business_engine import BusinessInsightsEngine


question = "Show total sales for each region."

engine = BusinessInsightsEngine()

result = engine.ask(question)


print("\nUser Question:")
print(result["question"])


print("\nGenerated SQL:")
print(result["sql"])


print("\nDatabase Result:")
for row in result["data"]:
    print(row)


print("\nBusiness Insight:")
print(result["insight"])


print("\nVisualization:")
print(result["visualization"])


print("\nStatus:")
print(result["status"])