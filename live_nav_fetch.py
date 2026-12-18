import pandas as pd
import requests
from pathlib import Path

# Folder to save downloaded NAV data
output_folder = Path("data/raw")
output_folder.mkdir(parents=True, exist_ok=True)

# Mutual fund scheme codes from the task
schemes = {
    "SBI_Bluechip": "119551",
    "ICICI_Bluechip": "120503",
    "Nippon_Large_Cap": "118632",
    "Axis_Bluechip": "144394",
    "Kotak_Bluechip": "120841"
}

for name, code in schemes.items():
    url = f"https://api.mfapi.in/mf/{code}"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        result = response.json()

        # Convert NAV records into a DataFrame
        df = pd.DataFrame(result.get("data", []))

        if not df.empty:
            output_file = output_folder / f"{name}_nav.csv"
            df.to_csv(output_file, index=False)

            print(name, "- Saved", len(df), "NAV records")
            print(df.head())
        else:
            print(name, "- No NAV records returned")

    except Exception as error:
        print(name, "- Error:", error)

print("\nNAV data fetching completed.")