# Business Insights Assistant

A GenAI-powered business analytics application that allows users to ask questions about business data in natural language and receive SQL-driven results, business insights, and appropriate visualizations.

The project combines **Generative AI, SQL, MySQL, FastAPI, Streamlit, and Power BI** into a single business analytics workflow.

---

## 1. Project Overview

Traditional business analytics often requires users to understand SQL, database structures, or BI tools before they can retrieve insights.

The **Business Insights Assistant** provides a natural-language interface over a structured business database.

A user can ask:

> Which category has the highest total sales?

The system can:

1. Understand the question using Gemini.
2. Generate an SQL query.
3. Validate the generated SQL for safety.
4. Execute the query against MySQL.
5. Return the relevant business data.
6. Generate a concise business insight.
7. Determine an appropriate visualization.
8. Display the result through Streamlit.

---

## 2. Problem Statement

Business data is often stored in relational databases, but extracting insights requires knowledge of SQL and database schemas.

The objective of this project is to build a system that allows non-technical users to interact with business data using natural language while maintaining a controlled and structured SQL execution pipeline.

---

## 3. Solution

The system introduces a natural-language query layer over a MySQL business database.

```text
User Question
      │
      ▼
    Gemini
      │
      ▼
Generated SQL
      │
      ▼
SQL Validation
      │
      ▼
    MySQL
      │
      ▼
Query Results
      │
      ├───────────────┐
      ▼               ▼
Gemini Insight   Visualization
      │               │
      └───────┬───────┘
              ▼
          Streamlit
```

---

## 4. Key Features

* Natural-language business queries
* Gemini-powered SQL generation
* SQL safety validation
* MySQL database integration
* Automated query execution
* AI-generated business insights
* Automatic visualization selection
* KPI, bar-chart, and table rendering
* Streamlit user interface
* FastAPI REST API
* Power BI business dashboard
* Development mode with predefined test cases
* Structured error handling
* Environment-variable based API-key management

---

## 5. Technology Stack

| Component          | Technology             |
| ------------------ | ---------------------- |
| Frontend / UI      | Streamlit              |
| API                | FastAPI                |
| API Server         | Uvicorn                |
| LLM                | Google Gemini          |
| Database           | MySQL                  |
| Database Connector | mysql-connector-python |
| Data Processing    | Pandas                 |
| Visualization      | Streamlit charts       |
| Business Dashboard | Power BI               |
| Configuration      | python-dotenv          |
| Language           | Python                 |

---

## 6. Project Architecture

```text
Business Insights Assistant
│
├── User Interface
│   └── Streamlit
│
├── API Layer
│   └── FastAPI
│
├── Business Logic
│   └── BusinessInsightsEngine
│
├── AI Layer
│   ├── Gemini SQL Generator
│   └── Business Insight Generator
│
├── Safety Layer
│   └── SQL Validator
│
├── Data Layer
│   ├── Query Engine
│   └── MySQL Database
│
├── Visualization Layer
│   └── Visualization Determination
│
└── BI Layer
    └── Power BI Dashboard
```

---

## 7. Database

The project uses a relational MySQL database containing business sales information.

The core schema contains:

```text
sales_fact
    │
    ├── products
    ├── customers
    └── regions
```

### Main tables

#### `sales_fact`

Contains transactional sales information.

#### `products`

Contains product-level information such as:

* Product
* Category
* Product key

#### `customers`

Contains customer information such as:

* Customer
* Segment
* Customer key

#### `regions`

Contains regional information such as:

* Region
* Region ID

The schema context is provided to the SQL generation layer so that Gemini can generate queries using the available tables and relationships.

---

## 8. Natural Language → SQL Pipeline

The central feature of the project is converting natural-language questions into SQL queries.

Example:

### User Question

```text
Which category has the highest total sales?
```

### Generated SQL

```sql
SELECT
    p.category,
    SUM(sf.sales) AS total_sales
FROM sales_fact AS sf
JOIN products AS p
    ON sf.product_key = p.product_key
GROUP BY p.category
ORDER BY total_sales DESC
LIMIT 1;
```

### Result

```text
Technology
$827,455.94
```

The generated query is not executed immediately.

It first passes through the SQL validation layer.

---

## 9. SQL Validation

Generated SQL is treated as untrusted input.

The SQL validation layer checks whether the generated query satisfies the application's safety requirements before allowing it to reach the database.

The pipeline is:

```text
Gemini
  ↓
Generated SQL
  ↓
SQL Validator
  ↓
Valid?
 ├── No  → SQL validation error
 └── Yes → MySQL
```

This provides an additional control layer between the LLM and the database.

---

## 10. Query Execution

After validation, the query engine executes the SQL against MySQL.

Example result:

```python
{
    "category": "Technology",
    "total_sales": 827455.94
}
```

Database failures are handled separately from SQL-generation and validation failures.

---

## 11. Business Insight Generation

The raw database result is passed to the business insight generation layer.

For example:

```text
The product category with the highest total sales is
Technology, with total sales of $827,455.94.
```

This allows the application to provide both:

* Structured data
* Human-readable business interpretation

---

## 12. Dynamic Visualization

The visualization module examines the returned data and determines an appropriate visualization.

Current supported visualization types include:

### KPI

Used when the result contains a single numeric business metric.

Example:

```text
Total Sales
$722,051.96
```

### Bar Chart

Used when categorical and numeric data are available.

Example:

```text
Region       Total Sales

West         $710,219.77
East         $669,518.85
Central      $492,646.90
South        $389,151.45
```

### Table

Used as a fallback when the data does not map naturally to the supported visualizations.

---

## 13. Streamlit Application

Streamlit provides the main user-facing interface.

The application displays:

```text
Business Question
       ↓
Business Insight
       ↓
Data
       ↓
Visualization
       ↓
Generated SQL
```

Example questions include:

```text
Show total sales for each region.

What are the top 5 products by total sales?

Compare total sales across customer segments.

What were the total sales in 2018?

Which product category had the highest sales in the West region?

Which category has the highest total sales?
```

---

## 14. FastAPI

FastAPI exposes the business-insights functionality as a REST API.

### Health Check

```http
GET /
```

### Business Question

```http
POST /ask
```

Request:

```json
{
    "question": "Show total sales for each region."
}
```

Example response:

```json
{
    "question": "Show total sales for each region.",
    "sql": "SELECT ...",
    "data": [
        {
            "region_name": "West",
            "total_sales": 710219.77
        }
    ],
    "insight": "West has the highest total sales...",
    "visualization": {
        "chart_type": "bar",
        "x_axis": "region_name",
        "y_axis": "total_sales"
    },
    "status": "success"
}
```

FastAPI allows the business engine to be consumed independently of the Streamlit interface.

---

## 15. Power BI

Power BI is used as the business intelligence dashboard component of the project.

The dashboard connects to the business data and provides an overview of metrics such as:

* Total sales
* Sales by region
* Sales by category
* Sales by customer segment
* Sales trends

The Power BI dashboard complements the natural-language assistant:

```text
Power BI
    ↓
Persistent business dashboard
```

while:

```text
Streamlit + Gemini
    ↓
Ad-hoc natural-language analysis
```

Dynamic Power BI visualization driven directly by natural-language queries is considered a future enhancement.

---

## 16. Development Mode

The project includes a development mode that uses predefined test cases.

This is useful when:

* Gemini API quota is temporarily unavailable.
* The UI needs to be tested.
* Visualization logic needs to be tested.
* API behavior needs to be tested.
* Deterministic results are required during development.

Development mode follows:

```text
Question
   ↓
Predefined Test Case
   ↓
Visualization Engine
   ↓
Streamlit / FastAPI
```

Production mode follows:

```text
Question
   ↓
Gemini
   ↓
SQL
   ↓
Validation
   ↓
MySQL
   ↓
Insight
   ↓
Visualization
```

The same downstream application components are used in both modes.

---

## 17. Project Structure

```text
Business Insights/
│
├── app/
│   ├── business_engine.py
│   ├── llm.py
│   ├── sql_validator.py
│   ├── query_engine.py
│   ├── insight_generator.py
│   ├── visualization.py
│   ├── schema_context.py
│   └── test_cases.py
│
├── streamlit_app.py
├── fastapi_app.py
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
└── README.md
```

> Do not commit `.env` to GitHub. It contains private API credentials.

---

## 18. Environment Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd "Business Insights"
```

### 2. Create a virtual environment

Windows:

```powershell
python -m venv venv
```

Activate it:

```powershell
venv\Scripts\activate
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

---

## 19. Environment Variables

Create a `.env` file:

```env
GEMINI_API_KEY=your_gemini_api_key
```

If database credentials are also configured through environment variables in the project, add the corresponding MySQL variables.

Never commit actual credentials to source control.

---

## 20. Running Streamlit

From the project root:

```powershell
streamlit run streamlit_app.py
```

The application will open in the browser.

For development/testing, keep:

```python
DEVELOPMENT_MODE = True
```

When Gemini is available and live testing is required:

```python
DEVELOPMENT_MODE = False
```

---

## 21. Running FastAPI

If `fastapi_app.py` is inside the `app` directory:

```powershell
python -m uvicorn app.fastapi_app:app --reload
```

If it is in the project root:

```powershell
python -m uvicorn fastapi_app:app --reload
```

FastAPI documentation is available at:

```text
http://127.0.0.1:8000/docs
```

---

## 22. Example End-to-End Questions

### Regional Sales

```text
Show total sales for each region.
```

Expected visualization:

```text
Bar chart
```

### Top Products

```text
What are the top 5 products by total sales?
```

Expected visualization:

```text
Bar chart
```

### Customer Segments

```text
Compare total sales across customer segments.
```

Expected visualization:

```text
Bar chart
```

### Annual Sales

```text
What were the total sales in 2018?
```

Expected visualization:

```text
KPI
```

### Regional Category Analysis

```text
Which product category had the highest sales in the West region?
```

Expected visualization:

```text
KPI
```

### Overall Category Analysis

```text
Which category has the highest total sales?
```

Expected visualization:

```text
KPI
```

---

## 23. Error Handling

The business engine distinguishes between different failure points.

Current statuses include:

```text
success
sql_generation_error
sql_validation_error
database_error
no_data
insight_generation_error
api_quota_error
api_timeout_error
api_connection_error
api_error
```

This allows the application to provide more meaningful feedback instead of treating every failure as a generic error.

---

## 24. Design Principles

The project follows several important engineering principles:

### Separation of concerns

Each major responsibility is implemented separately:

```text
LLM
SQL validation
Database execution
Insight generation
Visualization
UI
API
```

### Safety before execution

LLM-generated SQL is validated before database execution.

### Modular architecture

The Streamlit interface, FastAPI API, and business engine are separated so that the core business logic can be reused.

### Development/production separation

Predefined test cases allow deterministic development without depending on the availability of the Gemini API.

---

## 25. Current Limitations

The current MVP has several limitations:

* Gemini API usage is subject to API quotas and rate limits.
* Visualization support is currently limited to KPI, bar chart, and table outputs.
* SQL generation quality depends on the underlying LLM.
* The Power BI dashboard is currently a separate business-dashboard component rather than being dynamically driven by each natural-language query.
* Authentication and authorization are not currently implemented.
* Production deployment and scalability require additional configuration.

---

## 26. Future Enhancements

Possible future improvements include:

* Dynamic Power BI integration
* More visualization types
* Automatic chart selection using richer semantic analysis
* Query history
* Conversational follow-up questions
* User authentication
* Role-based database access
* Query caching
* Database metadata discovery
* Improved SQL validation
* Cloud deployment
* Monitoring and logging
* Cost and token optimization
* Multi-database support

---

## 27. Project Outcome

The project demonstrates an end-to-end **GenAI-powered business analytics workflow**:

```text
Natural Language
      ↓
Generative AI
      ↓
SQL Generation
      ↓
SQL Validation
      ↓
Relational Database
      ↓
Business Data
      ↓
AI-generated Insight
      ↓
Visualization
      ↓
Business User
```

It combines **Generative AI, SQL, database engineering, API development, data visualization, and business intelligence** into a single application.

---

## 28. Author

Developed as a project focused on applying Generative AI to practical business analytics and decision-support workflows.
