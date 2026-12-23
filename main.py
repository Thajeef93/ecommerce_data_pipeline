
from src.extract import extract_data
from src.transform import transform_data
from src.load import load_data


def run_pipeline():
    print("=" * 50)
    print("E-COMMERCE ETL PIPELINE STARTED")
    print("=" * 50)

    try:
        # STEP 1: EXTRACT
        print("\nSTEP 1: EXTRACT")
        raw_data = extract_data()

        print(f"Extracted records: {len(raw_data)}")

        # STEP 2: TRANSFORM
        print("\nSTEP 2: TRANSFORM")
        cleaned_data = transform_data(raw_data)

        print(f"Cleaned records: {len(cleaned_data)}")

        # STEP 3: LOAD
        print("\nSTEP 3: LOAD")
        load_data()

        print("\n" + "=" * 50)
        print("ETL PIPELINE COMPLETED SUCCESSFULLY!")
        print("=" * 50)

    except Exception as error:
        print("\nETL PIPELINE FAILED!")
        print("Error:", error)
        raise


if __name__ == "__main__":
    run_pipeline()
