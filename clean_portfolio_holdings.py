import pandas as pd
from pathlib import Path

files = list(Path("data/raw").glob("*09_portfolio_holdings.csv"))

if not files:
    print("Portfolio holdings file not found.")
else:
    df = pd.read_csv(files[0])

    df.columns = df.columns.str.strip().str.lower()

    df["stock_symbol"] = df["stock_symbol"].astype("string").str.strip()
    df["stock_name"] = df["stock_name"].astype("string").str.strip()
    df["sector"] = df["sector"].astype("string").str.strip()

    df["portfolio_date"] = pd.to_datetime(
        df["portfolio_date"], errors="coerce"
    )

    numeric_columns = [
        "amfi_code",
        "weight_pct",
        "market_value_cr",
        "current_price_inr"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    df = df.dropna(
        subset=["amfi_code", "stock_symbol", "portfolio_date"]
    )

    df = df.drop_duplicates(
        subset=["amfi_code", "stock_symbol", "portfolio_date"]
    )

    df = df.sort_values(["portfolio_date", "amfi_code"])

    output = Path("data/processed")
    output.mkdir(parents=True, exist_ok=True)

    output_file = output / "portfolio_holdings_cleaned.csv"
    df.to_csv(output_file, index=False)

    print("Rows saved:", len(df))
    print("Saved to:", output_file)