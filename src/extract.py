
from pathlib import Path
import pandas as pd


def extract_data():
    # Find the project directory
    project_dir = Path(__file__).resolve().parent.parent

    # Locate the Excel dataset
    file_path = project_dir / "data" / "raw" / "Online Retail.xlsx"

    # Check that the file exists
    if not file_path.exists():
        raise FileNotFoundError(f"Dataset not found: {file_path}")

    # Read the Excel file
    print("Extracting e-commerce data...")

    df = pd.read_excel(file_path, engine="openpyxl")

    return df


if __name__ == "__main__":
    data = extract_data()

    print("\nDataset successfully extracted!")
    print("Number of rows and columns:", data.shape)

    print("\nColumn names:")
    print(data.columns.tolist())

    print("\nFirst 5 records:")
    print(data.head())

    print("\nDataset information:")
    data.info()
    # Save a small sample for GitHub
    project_dir = Path(__file__).resolve().parent.parent
    sample_path = project_dir / "data" / "sample" / "online_retail_sample.csv"

    data.head(100).to_csv(sample_path, index=False)

    print("\nSample dataset saved:", sample_path)

    print("\n--- DATA QUALITY ANALYSIS ---")

    # 1. Missing values
    print("\nMissing values:")
    print(data.isnull().sum())

    # 2. Duplicate records
    print("\nDuplicate records:", data.duplicated().sum())

    # 3. Negative or zero quantities
    print(
        "\nRecords with quantity <= 0:",
        (data["Quantity"] <= 0).sum()
    )

    # 4. Zero or negative unit prices
    print(
        "\nRecords with unit price <= 0:",
        (data["UnitPrice"] <= 0).sum()
    )

    # 5. Cancelled invoices
    print(
        "\nCancelled invoices:",
        data["InvoiceNo"].astype(str).str.startswith("C").sum()
    )
