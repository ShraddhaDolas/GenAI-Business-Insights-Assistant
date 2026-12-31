from sql_validator import validate_sql


test_queries = [

    # Should PASS
    """
    SELECT
        p.category,
        SUM(sf.sales) AS total_sales
    FROM sales_fact sf
    JOIN products p
        ON sf.product_key = p.product_key
    GROUP BY p.category
    ORDER BY total_sales DESC
    LIMIT 1;
    """,

    # Should FAIL
    """
    DELETE FROM products;
    """,

    # Should FAIL
    """
    DROP TABLE products;
    """,

    # Should FAIL
    """
    SELECT * FROM users;
    """,

    # Should FAIL
    """
    SELECT * FROM products;
    DROP TABLE products;
    """
]


for i, query in enumerate(test_queries, start=1):

    is_valid, message = validate_sql(query)

    print(f"\nTest {i}")
    print("Valid:", is_valid)
    print("Message:", message)