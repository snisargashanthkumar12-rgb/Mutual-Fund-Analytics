import pandas as pd
from pathlib import Path

files = list(Path("data/raw").glob("*07_scheme_performance.csv"))

if not files:
    print("Scheme performance file not found.")
else:
    df = pd.read_csv(files[0])

    df.columns = df.columns.str.strip().str.lower()

    df["scheme_name"] = df["scheme_name"].astype("string").str.strip()

    numeric_columns = [
        "amfi_code", "return_1yr_pct", "return_3yr_pct",
        "return_5yr_pct", "benchmark_3yr_pct", "alpha",
        "beta", "sharpe_ratio", "sortino_ratio",
        "std_dev_ann_pct", "max_drawdown_pct", "aum_crore",
        "expense_ratio_pct", "morningstar_rating"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

    df = df.dropna(subset=["amfi_code", "scheme_name"])
    df = df.drop_duplicates(subset=["amfi_code"])
    df = df.sort_values("scheme_name")

    output = Path("data/processed")
    output.mkdir(parents=True, exist_ok=True)

    output_file = output / "scheme_performance_cleaned.csv"
    df.to_csv(output_file, index=False)

    print("Rows saved:", len(df))
    print("Saved to:", output_file)