import pandas as pd
from pathlib import Path

raw_folder = Path("data/raw")
processed_folder = Path("data/processed")
processed_folder.mkdir(parents=True, exist_ok=True)

files = list(raw_folder.glob("*04_monthly_sip_inflows.csv"))

if not files:
    print("SIP inflows file not found!")
else:
    df = pd.read_csv(files[0])
    df.columns = df.columns.str.strip()

    df["month"] = pd.to_datetime(df["month"], errors="coerce")

    numeric_cols = [
        "sip_inflow_crore",
        "active_sip_accounts_crore",
        "new_sip_accounts_lakh",
        "sip_aum_lakh_crore",
        "yoy_growth_pct"
    ]

    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(subset=["month"])
    df = df.drop_duplicates(subset=["month"])
    df = df.sort_values("month")

    output = processed_folder / "sip_inflows_cleaned.csv"
    df.to_csv(output, index=False)

    print("SIP inflows cleaning completed!")
    print("Rows saved:", len(df))
    print("Saved to:", output)
    print(df.head())