import pandas as pd
from pathlib import Path

raw_folder = Path("data/raw")
processed_folder = Path("data/processed")
processed_folder.mkdir(parents=True, exist_ok=True)

files = list(raw_folder.glob("*02_nav_history.csv"))

if not files:
    print("NAV history file not found!")
else:
    df = pd.read_csv(files[0])

    # Standardize column names
    df.columns = (
        df.columns.astype(str)
        .str.strip()
        .str.lower()
        .str.replace("_", " ", regex=False)
    )

    print("Columns found:", df.columns.tolist())

    code_col = next(
        (c for c in df.columns if "amfi" in c or "mf code" in c),
        None
    )

    if code_col is None:
        print("Fund code column not found. Check the columns above.")
    elif "date" not in df.columns or "nav" not in df.columns:
        print("Date or NAV column not found.")
    else:
        df["date"] = pd.to_datetime(df["date"], errors="coerce")
        df["nav"] = pd.to_numeric(df["nav"], errors="coerce")
        df = df.dropna(subset=[code_col, "date", "nav"])
        df = df[df["nav"] > 0]
        df = df.sort_values([code_col, "date"])
        df = df.drop_duplicates(
            subset=[code_col, "date"], keep="last"
        )

        output = processed_folder / "nav_history_cleaned.csv"
        df.to_csv(output, index=False)

        print("NAV history cleaning completed!")
        print("Rows saved:", len(df))
        print("Saved to:", output)