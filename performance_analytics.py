import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from scipy.stats import linregress

# File locations
DATA = Path("data/processed")
OUTPUT = Path("reports")
OUTPUT.mkdir(exist_ok=True)

# Load data
nav = pd.read_csv(DATA / "nav_history_cleaned.csv")
bench = pd.read_csv(DATA / "benchmark_indices_cleaned.csv")

# Standardize column names
nav.columns = nav.columns.str.strip().str.lower().str.replace(" ", "_")
bench.columns = bench.columns.str.strip().str.lower().str.replace(" ", "_")

# Handle AMFI column variations
if "amfi_code" not in nav.columns:
    raise ValueError(f"Check NAV columns: {nav.columns.tolist()}")

nav["date"] = pd.to_datetime(nav["date"], errors="coerce")
nav["nav"] = pd.to_numeric(nav["nav"], errors="coerce")
nav = nav.dropna(subset=["date", "nav", "amfi_code"])
nav = nav.sort_values(["amfi_code", "date"])
nav = nav.drop_duplicates(["amfi_code", "date"])

bench["date"] = pd.to_datetime(bench["date"], errors="coerce")
bench["close_value"] = pd.to_numeric(
    bench["close_value"], errors="coerce"
)
bench = bench.dropna(subset=["date", "close_value"])
bench = bench.sort_values("date")

# Identify benchmark names
names = bench["index_name"].astype(str)
nifty100_name = names[names.str.contains(
    r"NIFTY\s*100|NIFTY100", case=False, regex=True
)].drop_duplicates().tolist()

nifty50_name = names[names.str.contains(
    r"NIFTY\s*50|NIFTY50", case=False, regex=True
)].drop_duplicates().tolist()

if not nifty100_name or not nifty50_name:
    raise ValueError(
        "Nifty 50 or Nifty 100 not found. Check benchmark names."
    )

nifty100_name = nifty100_name[0]
nifty50_name = nifty50_name[0]

# Calculate daily NAV returns
nav["daily_return"] = nav.groupby("amfi_code")["nav"].pct_change()

# Build benchmark return series
benchmark_returns = {}
for name in [nifty100_name, nifty50_name]:
    temp = bench[bench["index_name"] == name].copy()
    temp = temp.sort_values("date").drop_duplicates("date")
    temp["return"] = temp["close_value"].pct_change()
    benchmark_returns[name] = temp.set_index("date")["return"]

# Annual risk-free rate: 6.5%
rf_daily = (1 + 0.065) ** (1 / 252) - 1

score_rows = []
alpha_rows = []
drawdown_rows = []

# Analyze each scheme
for code, group in nav.groupby("amfi_code"):
    group = group.sort_values("date").copy()
    group = group.dropna(subset=["daily_return"])
    if len(group) < 2:
        continue

    returns = group["daily_return"]
    mean_return = returns.mean()
    daily_std = returns.std()

    sharpe = (
        (mean_return - rf_daily) / daily_std * np.sqrt(252)
        if daily_std > 0 else np.nan
    )

    downside = returns[returns < 0].std()
    sortino = (
        (mean_return - rf_daily) / downside * np.sqrt(252)
        if pd.notna(downside) and downside > 0 else np.nan
    )

    # CAGR for 1, 3 and 5 years using available NAV history
    cagr = {}
    last_date = group["date"].max()
    last_nav = group.loc[group["date"].idxmax(), "nav"]

    for years in [1, 3, 5]:
        target_date = last_date - pd.DateOffset(years=years)
        earlier = group[group["date"] <= target_date]

        if len(earlier) and earlier.iloc[-1]["nav"] > 0:
            start_nav = earlier.iloc[-1]["nav"]
            actual_years = (
                (last_date - earlier.iloc[-1]["date"]).days / 365.25
            )
            cagr[years] = (
                (last_nav / start_nav) ** (1 / actual_years) - 1
                if actual_years > 0 else np.nan
            )
        else:
            cagr[years] = np.nan

    # Maximum drawdown and dates
    values = group.set_index("date")["nav"]
    running_max = values.cummax()
    drawdowns = values / running_max - 1
    trough_date = drawdowns.idxmin()
    peak_date = values.loc[:trough_date].idxmax()

    drawdown_rows.append({
        "amfi_code": code,
        "max_drawdown": drawdowns.min(),
        "peak_date": peak_date,
        "trough_date": trough_date
    })

    # Alpha and beta versus Nifty 100
    fund_returns = group.set_index("date")["daily_return"]
    paired = pd.concat(
        [fund_returns, benchmark_returns[nifty100_name]],
        axis=1, join="inner"
    ).dropna()
    paired.columns = ["fund_return", "benchmark_return"]

    alpha = np.nan
    beta = np.nan
    if len(paired) >= 30 and paired["benchmark_return"].std() > 0:
        result = linregress(
            paired["benchmark_return"], paired["fund_return"]
        )
        alpha = result.intercept * 252
        beta = result.slope

    alpha_rows.append({
        "amfi_code": code,
        "alpha": alpha,
        "beta": beta,
        "observations": len(paired)
    })

    score_rows.append({
        "amfi_code": code,
        "daily_mean_return": mean_return,
        "sharpe_ratio": sharpe,
        "sortino_ratio": sortino,
        "cagr_1yr": cagr[1],
        "cagr_3yr": cagr[3],
        "cagr_5yr": cagr[5]
    })

scores = pd.DataFrame(score_rows)
alphas = pd.DataFrame(alpha_rows)
drawdowns = pd.DataFrame(drawdown_rows)

# Add scheme names and expense ratios
master = pd.read_csv(DATA / "fund_master_cleaned.csv")
master.columns = master.columns.str.strip().str.lower().str.replace(" ", "_")

keep = ["amfi_code", "scheme_name", "expense_ratio_pct"]
keep = [c for c in keep if c in master.columns]
master = master[keep].drop_duplicates("amfi_code")

scores = scores.merge(master, on="amfi_code", how="left")
scores = scores.merge(drawdowns, on="amfi_code", how="left")
scores = scores.merge(alphas, on="amfi_code", how="left")

# Rank-based scorecard (higher score is better)
scores["return_rank"] = scores["cagr_3yr"].rank(pct=True)
scores["sharpe_rank"] = scores["sharpe_ratio"].rank(pct=True)
scores["alpha_rank"] = scores["alpha"].rank(pct=True)

if "expense_ratio_pct" in scores.columns:
    scores["expense_rank"] = (
        1 - scores["expense_ratio_pct"].rank(pct=True)
    )
else:
    scores["expense_rank"] = np.nan

scores["drawdown_rank"] = (
    1 - scores["max_drawdown"].rank(pct=True)
)

scores["score"] = 100 * (
    0.30 * scores["return_rank"]
    + 0.25 * scores["sharpe_rank"]
    + 0.20 * scores["alpha_rank"]
    + 0.15 * scores["expense_rank"]
    + 0.10 * scores["drawdown_rank"]
)

scores = scores.sort_values("score", ascending=False)
scores.to_csv(OUTPUT / "fund_scorecard.csv", index=False)
alphas.to_csv(OUTPUT / "alpha_beta.csv", index=False)

# Benchmark comparison: top five funds vs Nifty 50 and Nifty 100
top_codes = scores.head(5)["amfi_code"].tolist()
last_date = nav["date"].max()
start_date = last_date - pd.DateOffset(years=3)

plt.figure(figsize=(12, 7))

for code in top_codes:
    temp = nav[
        (nav["amfi_code"] == code) &
        (nav["date"] >= start_date)
    ].sort_values("date")

    if not temp.empty:
        normalized = temp["nav"] / temp["nav"].iloc[0] * 100
        plt.plot(temp["date"], normalized, label=str(code))

for name in [nifty50_name, nifty100_name]:
    temp = bench[
        (bench["index_name"] == name) &
        (bench["date"] >= start_date)
    ].sort_values("date")

    if not temp.empty:
        normalized = (
            temp["close_value"] / temp["close_value"].iloc[0] * 100
        )
        plt.plot(temp["date"], normalized, label=name, linewidth=2)

plt.title("Top Funds vs Nifty 50 and Nifty 100 — 3 Years")
plt.xlabel("Date")
plt.ylabel("Growth of 100")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig(OUTPUT / "benchmark_comparison.png", dpi=300)
plt.close()

print("Analysis completed.")
print("Schemes analyzed:", len(scores))
print("Scorecard:", OUTPUT / "fund_scorecard.csv")
print("Alpha-Beta:", OUTPUT / "alpha_beta.csv")
print("Chart:", OUTPUT / "benchmark_comparison.png")
# Calculate annualized tracking error against both benchmarks
tracking_rows = []

for code in scores["amfi_code"]:
    fund = nav[nav["amfi_code"] == code].set_index("date")["daily_return"]
    row = {"amfi_code": code}

    for label, name in [
        ("nifty50", nifty50_name),
        ("nifty100", nifty100_name)
    ]:
        paired = pd.concat(
            [fund, benchmark_returns[name]], axis=1, join="inner"
        ).dropna()

        row[f"tracking_error_{label}"] = (
            (paired.iloc[:, 0] - paired.iloc[:, 1]).std() * np.sqrt(252)
            if len(paired) > 1 else np.nan
        )

    tracking_rows.append(row)

tracking_df = pd.DataFrame(tracking_rows)

scores = scores.drop(
    columns=["tracking_error_nifty50", "tracking_error_nifty100"],
    errors="ignore"
).merge(tracking_df, on="amfi_code", how="left")

scores.to_csv(OUTPUT / "fund_scorecard.csv", index=False)

print("Annualized tracking error calculated.")
print("Updated fund_scorecard.csv with tracking error columns.")