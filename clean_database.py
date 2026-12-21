import pandas as pd
import sqlite3
from pathlib import Path

processed_folder = Path("data/processed")
database_path = Path("bluestock_mf.db")

csv_files = list(processed_folder.glob("*.csv"))

connection = sqlite3.connect(database_path)

for file in csv_files:
    table_name = file.stem.replace("_cleaned", "")

    df = pd.read_csv(file)

    df.to_sql(
        table_name,
        connection,
        if_exists="replace",
        index=False
    )

    print(f"Loaded {table_name}: {len(df)} rows")

connection.close()

print("\nDatabase created:", database_path)