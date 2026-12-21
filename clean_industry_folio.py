import pandas as pd
from pathlib import Path

input_file = Path("data/raw")
output_folder = Path("data/processed")

files = list(input_file.glob("*06_industry_folio_count.csv"))

if not files:
    print("Industry folio count file not found.")
else:
    df = pd.read_csv(files[0])

    df.columns = df.columns.str.strip().str.lower()

    df["month"] = pd.to_datetime(df["month"], errors="coerce")

    numeric_columns = [
        "total_folios_crore",
        "equity_folios_crore",
        "debt_folios_crore",
        "hybrid_folios_crore",
        "others_folios_crore"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    df = df.dropna(subset=["month"])
    df = df.drop_duplicates(subset=["month"])
    df = df.sort_values("month")

    output_folder.mkdir(parents=True, exist_ok=True)

    output_file = output_folder / "industry_folio_cleaned.csv"
    df.to_csv(output_file, index=False)

    print("Rows saved:", len(df))
    print("Saved to:", output_file)