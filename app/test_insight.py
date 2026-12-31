from insight_generator import BusinessInsightGenerator


generator = BusinessInsightGenerator()


question = "Which category has the highest total sales?"

sql = """
SELECT
    p.category,
    SUM(sf.sales) AS total_sales
FROM sales_fact AS sf
JOIN products AS p
    ON sf.product_key = p.product_key
GROUP BY p.category
ORDER BY total_sales DESC
LIMIT 1;
"""


results = [
    {
        "category": "Technology",
        "total_sales": 827455.94
    }
]


insight = generator.generate_insight(
    question,
    sql,
    results
)


print("\nBusiness Insight:")
print(insight)