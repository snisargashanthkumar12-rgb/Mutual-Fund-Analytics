import pandas as pd
from pathlib import Path

# Load investor transactions
file_path = "data/processed/investor_transactions_cleaned.csv"
df = pd.read_csv(file_path)

df["transaction_date"] = pd.to_datetime(
    df["transaction_date"], errors="coerce"
)
df["amount_inr"] = pd.to_numeric(
    df["amount_inr"], errors="coerce"
)

df = df.dropna(
    subset=["investor_id", "transaction_date", "amount_inr"]
)

# Find each investor's first transaction year
first_year = df.groupby("investor_id")[
    "transaction_date"
].min().dt.year.rename("cohort_year")

df = df.join(first_year, on="investor_id")

# Total invested excludes redemption transactions
investments = df[
    df["transaction_type"].isin(["SIP", "Lumpsum"])
]

cohort_totals = investments.groupby("cohort_year")[
    "amount_inr"
].sum().rename("total_invested_inr")

# Average SIP amount by cohort
sip = df[df["transaction_type"] == "SIP"]

cohort_sip = sip.groupby("cohort_year")[
    "amount_inr"
].mean().rename("avg_sip_amount_inr")

# Most frequently chosen fund for each cohort
fund_counts = investments.groupby(
    ["cohort_year", "amfi_code"]
).size().reset_index(name="transaction_count")

top_funds = fund_counts.loc[
    fund_counts.groupby("cohort_year")[
        "transaction_count"
    ].idxmax()
].set_index("cohort_year")["amfi_code"].rename(
    "top_fund_amfi_code"
)

summary = pd.concat(
    [cohort_totals, cohort_sip, top_funds], axis=1
).reset_index()

Path("reports").mkdir(exist_ok=True)
summary.to_csv("reports/investor_cohort_analysis.csv", index=False)

print("Investor cohort analysis created.")
print(summary.to_string(index=False))