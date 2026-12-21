import pandas as pd
from pathlib import Path

files = list(Path("data/raw").glob("*08_investor_transactions.csv"))

if not files:
    print("Investor transactions file not found.")
else:
    df = pd.read_csv(files[0])

    df.columns = df.columns.str.strip().str.lower()

    df["transaction_date"] = pd.to_datetime(
        df["transaction_date"], errors="coerce"
    )

    df["transaction_type"] = df["transaction_type"].astype("string").str.strip()
    df["state"] = df["state"].astype("string").str.strip()
    df["city"] = df["city"].astype("string").str.strip()

    numeric_columns = [
        "investor_id",
        "amfi_code",
        "amount_inr",
        "annual_income_lakh"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    df = df.dropna(subset=["transaction_date", "investor_id", "amfi_code"])
    df = df.drop_duplicates()
    df = df.sort_values("transaction_date")

    output = Path("data/processed")
    output.mkdir(parents=True, exist_ok=True)

    output_file = output / "investor_transactions_cleaned.csv"
    df.to_csv(output_file, index=False)

    print("Rows saved:", len(df))
    print("Saved to:", output_file)