
import pandas as pd
from src.extract import extract_data
from pathlib import Path

def transform_data(df):
    print("\nStarting data transformation...")

    # Work on a copy so the original data remains unchanged
    df = df.copy()

    original_rows = len(df)

    # 1. Remove exact duplicate records
    df = df.drop_duplicates()

    # 2. Remove records without a product description
    df = df.dropna(subset=["Description"])

    # 3. Exclude cancelled invoices
    df = df[
        ~df["InvoiceNo"].astype(str).str.startswith("C")
    ]

    # 4. Keep only positive quantities
    df = df[df["Quantity"] > 0]

    # 5. Keep only positive unit prices
    df = df[df["UnitPrice"] > 0]

    # 6. Calculate total sales revenue per transaction line
    df["TotalSales"] = df["Quantity"] * df["UnitPrice"]

    print("\nTransformation completed!")
    print("Original rows:", original_rows)
    print("Cleaned rows:", len(df))
    print("Removed rows:", original_rows - len(df))

    print("\nCleaned dataset preview:")
    print(df.head())

    print("\nRemaining missing values:")
    print(df.isnull().sum())
    # Save cleaned dataset
    project_dir = Path(__file__).resolve().parent.parent
    output_path = project_dir / "data" / "processed" / "cleaned_online_retail.csv"

    df.to_csv(output_path, index=False)

    print("\nCleaned dataset saved successfully!")
    print("File location:", output_path)

    return df


if __name__ == "__main__":
    raw_data = extract_data()
    cleaned_data = transform_data(raw_data)

    print("\nTotal sales revenue: £", round(
        cleaned_data["TotalSales"].sum(), 2
    ))
