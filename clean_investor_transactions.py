import pandas as pd
from pathlib import Path

# Find the raw investor transactions file
files = list(Path("data/raw").glob("*08_investor_transactions.csv"))

if not files:
    print("Investor transactions file not found.")

else:
    # Read the original data
    df = pd.read_csv(files[0])

    # Clean column names
    df.columns = df.columns.str.strip().str.lower()

    # Keep investor_id as text (it contains values like INV003054)
    df["investor_id"] = df["investor_id"].astype("string").str.strip()

    # Convert transaction date
    df["transaction_date"] = pd.to_datetime(
        df["transaction_date"], errors="coerce"
    )

    # Clean text columns
    text_columns = [
        "transaction_type",
        "state",
        "city",
        "city_tier",
        "age_group",
        "gender",
        "payment_mode",
        "kyc_status"
    ]

    for column in text_columns:
        if column in df.columns:
            df[column] = df[column].astype("string").str.strip()

    # Convert numeric columns
    numeric_columns = [
        "amfi_code",
        "amount_inr",
        "annual_income_lakh"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    # Remove invalid records and duplicate rows
    df = df.dropna(
        subset=["transaction_date", "investor_id", "amfi_code"]
    )
    df = df.drop_duplicates()

    # Sort by transaction date
    df = df.sort_values("transaction_date")

    # Save cleaned data
    output = Path("data/processed")
    output.mkdir(parents=True, exist_ok=True)

    output_file = output / "investor_transactions_cleaned.csv"
    df.to_csv(output_file, index=False)

    print("Rows saved:", len(df))
    print("Columns:", df.columns.tolist())
    print("Saved to:", output_file)