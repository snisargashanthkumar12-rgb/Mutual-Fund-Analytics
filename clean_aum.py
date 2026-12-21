import pandas as pd
from pathlib import Path

raw_folder = Path("data/raw")
processed_folder = Path("data/processed")
processed_folder.mkdir(parents=True, exist_ok=True)

files = list(raw_folder.glob("*03_aum_by_fund_house.csv"))

if not files:
    print("AUM dataset not found!")
else:
    df = pd.read_csv(files[0])
    df.columns = df.columns.str.strip()

    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    numeric_cols = [
        "aum_lakh_crore",
        "aum_crore",
        "num_schemes"
    ]

    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df["fund_house"] = df["fund_house"].astype("string").str.strip()

    df = df.dropna(subset=["date", "fund_house"])
    df = df[df["fund_house"] != ""]
    df = df.drop_duplicates(subset=["date", "fund_house"])
    df = df.sort_values(["date", "fund_house"])

    output = processed_folder / "aum_cleaned.csv"
    df.to_csv(output, index=False)

    print("AUM cleaning completed!")
    print("Rows saved:", len(df))
    print("Saved to:", output)
    print(df.head())