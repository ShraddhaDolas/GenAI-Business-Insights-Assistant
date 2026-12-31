TEST_CASES = {

    "regional_sales": {
        "question": "Show total sales for each region.",

        "sql": """SELECT
                r.region_name,
                SUM(sf.sales) AS total_sales
            FROM sales_fact AS sf
            JOIN regions AS r
                ON sf.region_id = r.region_id
            GROUP BY r.region_name
            ORDER BY total_sales DESC;""",

        "data": [
            {
                "region_name": "West",
                "total_sales": 710219.77
            },
            {
                "region_name": "East",
                "total_sales": 669518.85
            },
            {
                "region_name": "Central",
                "total_sales": 492646.90
            },
            {
                "region_name": "South",
                "total_sales": 389151.45
            }
        ],

        "insight": """Here are the total sales for each region:

            West: 710,219.77
            East: 669,518.85
            Central: 492,646.90
            South: 389,151.45""",

        "status": "success"
    },

    "top_products": {
        "question": "What are the top 5 products by total sales?",

        "sql": """SELECT
                p.product_name,
                SUM(sf.sales) AS total_sales
            FROM sales_fact AS sf
            JOIN products AS p
                ON sf.product_key = p.product_key
            GROUP BY p.product_name
            ORDER BY total_sales DESC
            LIMIT 5;""",

        "data": [
            {
                "product_name": "Canon imageCLASS 2200 Advanced Copier",
                "total_sales": 61599.83
            },
            {
                "product_name": "Fellowes PB500 Electric Punch Plastic Comb Binding Machine with Manual Bind",
                "total_sales": 27453.38
            },
            {
                "product_name": "Cisco TelePresence System EX90 Videoconferencing Unit",
                "total_sales": 22638.48
            },
            {
                "product_name": "HON 5400 Series Task Chairs for Big and Tall",
                "total_sales": 21870.57
            },
            {
                "product_name": "GBC DocuBind TL300 Electric Binding System",
                "total_sales": 19823.48
            }
        ],

        "insight": """The top 5 products by total sales are:

            1. Canon imageCLASS 2200 Advanced Copier: 61,599.83
            2. Fellowes PB500 Electric Punch Plastic Comb Binding Machine with Manual Bind: 27,453.38
            3. Cisco TelePresence System EX90 Videoconferencing Unit: 22,638.48
            4. HON 5400 Series Task Chairs for Big and Tall: 21,870.57
            5. GBC DocuBind TL300 Electric Binding System: 19,823.48""",

        "status": "success"
    },

    "customer_segments": {
        "question": "Compare total sales across customer segments.",

        "sql": """SELECT
                c.segment,
                SUM(sf.sales) AS total_sales
            FROM sales_fact AS sf
            JOIN customers AS c
                ON sf.customer_key = c.customer_key
            GROUP BY c.segment
            ORDER BY total_sales DESC;""",

        "data": [
            {
                "segment": "Consumer",
                "total_sales": 1148060.51
            },
            {
                "segment": "Corporate",
                "total_sales": 688494.14
            },
            {
                "segment": "Home Office",
                "total_sales": 424982.32
            }
        ],

        "insight": """Here's a comparison of total sales across customer segments:

            Consumer: 1,148,060.51
            Corporate: 688,494.14
            Home Office: 424,982.32""",

        "status": "success"
    },

    "sales_2018": {
        "question": "What were the total sales in 2018?",

        "sql": """SELECT
            SUM(sales) AS total_sales
            FROM sales_fact
            WHERE YEAR(order_date) = 2018;""",

        "data": [
            {
                "total_sales": 722051.96
            }
        ],

        "insight": (
            "The total sales in 2018 were 722,051.96."
        ),

        "status": "success"
    },


    "west_region_category": {
        "question": "Which product category had the highest sales in the West region?",

        "sql": """SELECT
                p.category,
                SUM(sf.sales) AS total_sales
            FROM sales_fact AS sf
            JOIN products AS p
                ON sf.product_key = p.product_key
            JOIN regions AS r
                ON sf.region_id = r.region_id
            WHERE r.region_name = 'West'
            GROUP BY p.category
            ORDER BY total_sales DESC
            LIMIT 1;""",

        "data": [
            {
                "category": "Technology",
                "total_sales": 247404.95
            }
        ],

        "insight": (
            "The product category with the highest sales "
            "in the West region was Technology, "
            "with total sales of 247,404.95."
        ),

        "status": "success"
    },


    "highest_category_sales": {
        "question": "Which category has the highest total sales?",

        "sql": """SELECT
                p.category,
                SUM(sf.sales) AS total_sales
            FROM sales_fact AS sf
            JOIN products AS p
                ON sf.product_key = p.product_key
            GROUP BY p.category
            ORDER BY total_sales DESC
            LIMIT 1;""",

        "data": [
            {
                "category": "Technology",
                "total_sales": 827455.94
            }
        ],

        "insight": (
            "The category with the highest total sales is "
            "Technology, with total sales of 827,455.94."
        ),

        "status": "success"
    }
}