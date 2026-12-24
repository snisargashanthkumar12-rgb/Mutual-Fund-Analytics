import pandas as pd

# Load fund performance data
file_path = "data/processed/scheme_performance_cleaned.csv"
funds = pd.read_csv(file_path)

def recommend_funds(risk_appetite):
    risk_appetite = risk_appetite.strip().title()

    # Match the selected risk appetite to fund risk grades
    risk_mapping = {
        "Low": ["Low"],
        "Moderate": ["Moderate", "Moderately High"],
        "High": ["High", "Very High"]
    }

    if risk_appetite not in risk_mapping:
        print("Choose Low, Moderate, or High.")
        return

    # Filter funds and rank by Sharpe ratio
    result = funds[
        funds["risk_grade"].isin(risk_mapping[risk_appetite])
    ].copy()

    result["sharpe_ratio"] = pd.to_numeric(
        result["sharpe_ratio"], errors="coerce"
    )

    result = result.dropna(subset=["sharpe_ratio"])
    result = result.sort_values(
        by="sharpe_ratio", ascending=False
    ).head(3)

    print("\nTop 3 Recommended Funds")
    print("Risk Appetite:", risk_appetite)

    print(result[
        ["scheme_name", "risk_grade", "sharpe_ratio"]
    ].to_string(index=False))


if __name__ == "__main__":
    appetite = input("Enter risk appetite (Low/Moderate/High): ")
    recommend_funds(appetite)