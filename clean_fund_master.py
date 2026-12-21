import pandas as pd
from pathlib import Path

raw_folder = Path("data/raw")
processed_folder = Path("data/processed")
processed_folder.mkdir(parents=True, exist_ok=True)

files = list(raw_folder.glob("*01_fund_master.csv"))

if not files:
    print("Fund master file not found!")
else:
    df = pd.read_csv(files[0])

    df.columns = df.columns.str.strip()

    df["amfi_code"] = df["amfi_code"].astype("string").str.strip()
    df["fund_house"] = df["fund_house"].astype("string").str.strip()

    df = df.dropna(subset=["amfi_code", "fund_house"])
    df = df[
        (df["amfi_code"] != "") &
        (df["fund_house"] != "")
    ]

    df = df.drop_duplicates(subset=["amfi_code"])

    output = processed_folder / "fund_master_cleaned.csv"
    df.to_csv(output, index=False)

    print("Fund master cleaning completed!")
    print("Rows saved:", len(df))
    print("Saved to:", output)