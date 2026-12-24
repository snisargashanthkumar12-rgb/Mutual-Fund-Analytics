import pandas as pd
from pathlib import Path

# Load cleaned NAV data
nav = pd.read_csv("data/processed/nav_history_cleaned.csv")

nav["date"] = pd.to_datetime(nav["date"])
nav["nav"] = pd.to_numeric(nav["nav"], errors="coerce")
nav = nav.dropna(subset=["amfi code", "date", "nav"])
nav = nav.sort_values(["amfi code", "date"])

# Calculate daily returns for each scheme
nav["daily_return"] = nav.groupby("amfi code")["nav"].pct_change()

results = []

for code, group in nav.groupby("amfi code"):
    returns = group["daily_return"].dropna()

    if len(returns) == 0:
        continue

    # Historical 5th percentile
    var_95 = returns.quantile(0.05)

    # Mean returns at or below the VaR threshold
    cvar_95 = returns[returns <= var_95].mean()

    results.append({
        "amfi_code": code,
        "observations": len(returns),
        "VaR_95_pct": var_95 * 100,
        "CVaR_95_pct": cvar_95 * 100
    })

report = pd.DataFrame(results)

Path("reports").mkdir(exist_ok=True)
report.to_csv("reports/var_cvar_report.csv", index=False)

print("VaR and CVaR report created.")
print("Schemes analysed:", len(report))
print(report.head().to_string(index=False))