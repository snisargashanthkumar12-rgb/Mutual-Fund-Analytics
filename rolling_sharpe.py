import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load NAV data
nav = pd.read_csv("data/processed/nav_history_cleaned.csv")
nav["date"] = pd.to_datetime(nav["date"])
nav["nav"] = pd.to_numeric(nav["nav"], errors="coerce")
nav = nav.dropna(subset=["amfi code", "date", "nav"])
nav = nav.sort_values(["amfi code", "date"])

# Select five schemes with the most NAV observations
counts = nav.groupby("amfi code").size()
top_codes = counts.nlargest(5).index

plt.figure(figsize=(12, 6))

for code in top_codes:
    data = nav[nav["amfi code"] == code].copy()
    data["daily_return"] = data["nav"].pct_change()

    # Rolling 90-observation Sharpe ratio, using 6.5% annual risk-free rate
    daily_rf = 0.065 / 252
    excess = data["daily_return"] - daily_rf

    rolling_mean = excess.rolling(90).mean()
    rolling_std = data["daily_return"].rolling(90).std()

    data["rolling_sharpe"] = (
        rolling_mean / rolling_std
    ) * (252 ** 0.5)

    plt.plot(data["date"], data["rolling_sharpe"], label=str(code))

plt.title("Rolling 90-Day Sharpe Ratio — Five Mutual Fund Schemes")
plt.xlabel("Date")
plt.ylabel("Rolling Sharpe Ratio")
plt.legend(title="AMFI Code")
plt.grid(True, alpha=0.3)
plt.tight_layout()

Path("reports").mkdir(exist_ok=True)
plt.savefig("reports/rolling_sharpe_chart.png", dpi=150)
plt.close()

print("Rolling Sharpe chart created.")
print("Saved to reports/rolling_sharpe_chart.png")