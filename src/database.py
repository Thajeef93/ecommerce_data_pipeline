import os
import pandas as pd
from sqlalchemy import create_engine, URL
from dotenv import load_dotenv

load_dotenv()


def get_database_connection():

    database_url = URL.create(
        drivername="postgresql+psycopg2",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST", "localhost"),
        port=os.getenv("DB_PORT", "5432"),
        database=os.getenv("DB_NAME")
    )

    engine = create_engine(database_url)

    return engine


def execute_query(sql_query):

    engine = get_database_connection()

    try:
        with engine.connect() as connection:
            df = pd.read_sql_query(sql_query, connection)

        return df

    finally:
        engine.dispose()


if __name__ == "__main__":

    query = """
        SELECT
            "Country",
            ROUND(SUM("TotalSales")::numeric, 2) AS total_revenue
        FROM online_retail
        GROUP BY "Country"
        ORDER BY total_revenue DESC
        LIMIT 5;
    """

    results = execute_query(query)

    print("\nTOP 5 COUNTRIES BY REVENUE:")
    print(results)