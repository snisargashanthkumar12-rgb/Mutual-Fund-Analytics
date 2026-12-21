import pandas as pd
from pathlib import Path

files = list(Path("data/raw").glob("*10_benchmark_indices.csv"))

if not files:
    print("Benchmark indices file not found.")
else:
    df = pd.read_csv(files[0])

    df.columns = df.columns.str.strip().str.lower()

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["index_name"] = df["index_name"].astype("string").str.strip()
    df["close_value"] = pd.to_numeric(
        df["close_value"], errors="coerce"
    )

    df = df.dropna(subset=["date", "index_name", "close_value"])
    df = df.drop_duplicates(subset=["date", "index_name"])
    df = df.sort_values(["date", "index_name"])

    output = Path("data/processed")
    output.mkdir(parents=True, exist_ok=True)

    output_file = output / "benchmark_indices_cleaned.csv"
    df.to_csv(output_file, index=False)

    print("Rows saved:", len(df))
    print("Saved to:", output_file)