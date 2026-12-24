Mutual Fund Analytics

Project Overview

This project analyzes mutual fund data to evaluate fund performance, investor transactions, assets under management (AUM), SIP inflows, portfolio holdings, and benchmark comparisons.

The project uses Python, SQL, SQLite, and Power BI to clean datasets, perform financial analysis, and create interactive dashboards.

Project Objectives

- Analyze daily NAV returns for mutual fund schemes.
- Calculate 1-year, 3-year, and 5-year CAGR where sufficient data is available.
- Evaluate risk-adjusted performance using Sharpe and Sortino ratios.
- Calculate alpha, beta, and maximum drawdown.
- Compare mutual fund performance against market benchmarks.
- Analyze investor transactions, demographics, payment modes, and KYC status.
- Develop a fund scorecard to compare scheme performance.

Technologies Used

- Python
- Pandas and NumPy
- Matplotlib and Seaborn
- SciPy
- SQLite and SQL
- Jupyter Notebook
- Power BI
- Git and GitHub

Project Structure

- "data/raw/" – Original datasets
- "data/processed/" – Cleaned datasets
- "notebooks/" – Exploratory data analysis and performance analytics notebooks
- "sql/" – Database schema and SQL queries
- "reports/" – Fund scorecard, alpha-beta analysis, and benchmark comparison chart
- "performance_analytics.py" – Fund performance calculations
- "Performance_Analytics.ipynb" – Performance analysis notebook
- "EDA.ipynb" – Exploratory data analysis notebook
- "Mutual_Fund_Analytics.pbix" – Power BI dashboard
- "README.md" – Project documentation

Key Analysis

- Daily returns and CAGR
- Sharpe and Sortino ratios
- Alpha and beta
- Maximum drawdown
- Fund performance scorecard and rankings
- Benchmark comparison
- SIP inflows and AUM analysis
- Investor transaction and demographic analysis

Reports

- "fund_scorecard.csv"
- "alpha_beta.csv"
- "benchmark_comparison.png"

Data Limitation

The available NAV history does not provide five complete years of observations for the schemes analyzed. Therefore, 5-year CAGR values are unavailable in the current scorecard. These values are not estimated or fabricated.

How to Run

1. Clone or download the repository.
2. Install the required Python libraries.
3. Run the data ingestion and cleaning scripts.
4. Execute the SQL scripts and performance analytics code.
5. Open the Jupyter notebooks to review the analysis.
6. Open "Mutual_Fund_Analytics.pbix" in Power BI Desktop to explore the dashboards.

Project Status

The project includes data cleaning, SQLite database creation, mutual fund performance analytics, exploratory analysis, reports, and Power BI dashboards.
