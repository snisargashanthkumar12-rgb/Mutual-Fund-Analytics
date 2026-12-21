import pandas as pd
from pathlib import Path

raw_folder = Path("data/raw")
processed_folder = Path("data/processed")
processed_folder.mkdir(parents=True, exist_ok=True)

files = list(raw_folder.glob("*05_category_inflows.csv"))

if not files:
    print("Category inflows file not found!")
else:
    df = pd.read_csv(files[0])
    df.columns = df.columns.str.strip()

    df["month"] = pd.to_datetime(df["month"], errors="coerce")
    df["net_inflow_crore"] = pd.to_numeric(
        df["net_inflow_crore"], errors="coerce"
    )
    df["category"] = df["category"].astype("string").str.strip()

    df = df.dropna(subset=["month", "category", "net_inflow_crore"])
    df = df[df["category"] != ""]
    df = df.drop_duplicates(subset=["month", "category"])
    df = df.sort_values(["month", "category"])

    output = processed_folder / "category_inflows_cleaned.csv"
    df.to_csv(output, index=False)

    print("Category inflows cleaning completed!")
    print("Rows saved:", len(df))
    print("Saved to:", output)