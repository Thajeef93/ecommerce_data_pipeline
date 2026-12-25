
import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL


def load_data():
    # Locate the project directory
    project_dir = Path(__file__).resolve().parent.parent

    # Load database credentials
    load_dotenv(project_dir / ".env")

    required_settings = [
        "DB_HOST", "DB_PORT", "DB_NAME",
        "DB_USER", "DB_PASSWORD"
    ]

    missing = [key for key in required_settings if not os.getenv(key)]

    if missing:
        raise ValueError(f"Missing database settings: {missing}")

    # Locate the cleaned CSV
    file_path = (
        project_dir / "data" / "processed"
        / "cleaned_online_retail.csv"
    )

    if not file_path.exists():
        raise FileNotFoundError(
            f"Cleaned dataset not found: {file_path}. "
            "Run the transformation step first."
        )

    # Read cleaned data
    print("Reading cleaned dataset...")
    df = pd.read_csv(
        file_path,
        dtype={
            "InvoiceNo": "string",
            "StockCode": "string"
        },
        low_memory=False
    )

    # Create PostgreSQL connection
    database_url = URL.create(
        drivername="postgresql+psycopg2",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT")),
        database=os.getenv("DB_NAME")
    )

    engine = create_engine(database_url)

    # Load data into PostgreSQL
    print("Loading data into PostgreSQL...")

    df.to_sql(
        name="online_retail",
        con=engine,
        if_exists="replace",
        index=False,
        chunksize=10000
    )

    # Verify the number of loaded records
    with engine.connect() as connection:
        count = connection.execute(
            text("SELECT COUNT(*) FROM online_retail")
        ).scalar_one()

    print("\nData loading completed successfully!")
    print("Records loaded:", count)
    print("Database table: online_retail")

    engine.dispose()


if __name__ == "__main__":
    load_data()
