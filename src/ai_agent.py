
import requests
from src.database import execute_query


def generate_sql(question):

    url = "http://localhost:11434/api/generate"

    prompt = f"""
    You are a PostgreSQL SQL generator.

    Database table: online_retail

    Columns:
    InvoiceNo, StockCode, Description, Quantity,
    InvoiceDate, UnitPrice, CustomerID, Country, TotalSales

    Rules:
    - Generate one SELECT query only.
    - Use double quotes around column names.
    - Never modify the database.
    - Return SQL only, without explanations or Markdown.
    - When analysing customers, exclude rows where CustomerID IS NULL.

    Question: {question}

    SQL:
    """

    payload = {
        "model": "qwen3:4b",
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(url, json=payload, timeout=600)
    response.raise_for_status()

    result = response.json()

    return result["response"].strip()


def validate_sql(sql_query):

    sql = sql_query.strip()

    if sql.startswith("```"):
        sql = sql.replace("```sql", "").replace("```", "").strip()

    if not sql.upper().startswith("SELECT"):
        raise ValueError("Only SELECT queries are allowed.")

    forbidden = [
        "INSERT", "UPDATE", "DELETE", "DROP",
        "ALTER", "CREATE", "TRUNCATE", "GRANT",
        "REVOKE", "COPY", "CALL", "DO"
    ]

    upper_sql = sql.upper()

    for keyword in forbidden:
        if keyword in upper_sql.split():
            raise ValueError(f"Forbidden SQL keyword: {keyword}")

    if ";" in sql.rstrip(";"):
        raise ValueError("Multiple SQL statements are not allowed.")

    return sql.rstrip(";")


def ask_database(question):

    print("\nGenerating SQL using Qwen3...")

    sql_query = generate_sql(question)

    sql_query = validate_sql(sql_query)

    print("\nGENERATED SQL:")
    print(sql_query)

    print("\nExecuting query in PostgreSQL...")

    results = execute_query(sql_query)

    return results

def explain_results(question, results):

    url = "http://localhost:11434/api/generate"

    prompt = f"""
You are an e-commerce business data analyst.

Original question:
{question}

Database results:
{results.to_string(index=False)}

Explain these results in simple English.

Important:
- All monetary values in this dataset are in British Pounds (GBP).
- Always use the £ symbol, never $.
- Do not change or invent numerical values.

Rules:
- Answer the original question directly.
- Mention important numbers where available.
- Keep the explanation concise.
- Do not invent information.
"""

    payload = {
        "model": "qwen3:4b",
        "prompt": prompt,
        "stream": False
    }

    response = requests.post(url, json=payload, timeout=600)
    response.raise_for_status()

    return response.json()["response"].strip()


if __name__ == "__main__":

    question = "Who are the top 5 customers by total spending?"

    print("\nYOUR QUESTION:")
    print(question)

    results = ask_database(question)

    print("\nAI DATABASE RESULTS:")
    print(results)

    print("\nAI BUSINESS EXPLANATION:")

    explanation = explain_results(question, results)

    print(explanation)
