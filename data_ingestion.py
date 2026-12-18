import pandas as pd
from pathlib import Path

# Locate the raw data folder
data_folder = Path("data/raw")

# Find all CSV files
csv_files = list(data_folder.glob("*.csv"))

print("Total CSV files found:", len(csv_files))

# Read and inspect each dataset
for file in csv_files:
    print("\n" + "=" * 50)
    print("Dataset:", file.name)

    try:
        df = pd.read_csv(file)

        print("Shape (rows, columns):", df.shape)
        print("\nColumn data types:")
        print(df.dtypes)

        print("\nFirst 5 rows:")
        print(df.head())

        print("\nMissing values:")
        print(df.isnull().sum())

    except Exception as e:
        print("Error loading file:", e)