import pandas as pd
from pathlib import Path

# Load investor transactions
df = pd.read_csv(
    "data/processed/investor_transactions_cleaned.csv"
)

df["transaction_date"] = pd.to_datetime(
    df["transaction_date"], errors="coerce"
)

# Keep SIP transactions only
sip = df[df["transaction_type"] == "SIP"].copy()
sip = sip.dropna(subset=["investor_id", "transaction_date"])
sip = sip.sort_values(["investor_id", "transaction_date"])

# Calculate gaps between consecutive SIP dates
sip["gap_days"] = (
    sip.groupby("investor_id")["transaction_date"]
    .diff()
    .dt.days
)

# Keep investors with at least 6 SIP transactions
summary = sip.groupby("investor_id").agg(
    sip_transactions=("transaction_date", "count"),
    avg_gap_days=("gap_days", "mean")
).reset_index()

summary = summary[summary["sip_transactions"] >= 6].copy()

# Flag investors with average gap greater than 35 days
summary["status"] = summary["avg_gap_days"].apply(
    lambda gap: "At-risk" if gap > 35 else "Continuous"
)

# Save report
Path("reports").mkdir(exist_ok=True)
output = "reports/sip_continuity_analysis.csv"
summary.to_csv(output, index=False)

# Print summary
print("SIP continuity analysis created.")
print("Eligible investors:", len(summary))

if len(summary) > 0:
    print("At-risk investors:", (summary["status"] == "At-risk").sum())
    print("Continuous investors:", (summary["status"] == "Continuous").sum())
    print(summary.head().to_string(index=False))
else:
    print("No investors met the 6-SIP transaction requirement.")