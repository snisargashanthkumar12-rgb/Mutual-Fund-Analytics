-- Bluestock Mutual Fund Analytics
-- 10 Analytical SQL Queries

-- 1. Count total mutual fund schemes
SELECT COUNT(*) AS total_schemes
FROM fund_master;

-- 2. Count schemes by fund house
SELECT fund_house, COUNT(*) AS total_schemes
FROM fund_master
GROUP BY fund_house
ORDER BY total_schemes DESC;

-- 3. Average expense ratio by category
SELECT category, ROUND(AVG(expense_ratio_pct), 2) AS avg_expense_ratio
FROM fund_master
GROUP BY category
ORDER BY avg_expense_ratio DESC;

-- 4. Top 10 schemes by 3-year return
SELECT scheme_name, fund_house, return_3yr_pct
FROM scheme_performance
WHERE return_3yr_pct IS NOT NULL
ORDER BY return_3yr_pct DESC
LIMIT 10;

-- 5. Top 10 schemes by assets under management
SELECT scheme_name, fund_house, aum_crore
FROM scheme_performance
WHERE aum_crore IS NOT NULL
ORDER BY aum_crore DESC
LIMIT 10;

-- 6. Monthly SIP inflow trend
SELECT month, sip_inflow_crore
FROM sip_inflows
ORDER BY month;

-- 7. Total net inflow by mutual fund category
SELECT category, ROUND(SUM(net_inflow_crore), 2) AS total_net_inflow
FROM category_inflows
GROUP BY category
ORDER BY total_net_inflow DESC;

-- 8. Total investor transaction amount by transaction type
SELECT transaction_type,
       COUNT(*) AS transaction_count,
       ROUND(SUM(amount_inr), 2) AS total_amount_inr
FROM investor_transactions
GROUP BY transaction_type
ORDER BY total_amount_inr DESC;

-- 9. Top 10 stocks by portfolio weight
SELECT stock_name, sector, ROUND(AVG(weight_pct), 2) AS avg_weight_pct
FROM portfolio_holdings
GROUP BY stock_name, sector
ORDER BY avg_weight_pct DESC
LIMIT 10;

-- 10. Highest closing value for each benchmark index
SELECT index_name, MAX(close_value) AS highest_close_value
FROM benchmark_indices
GROUP BY index_name
ORDER BY highest_close_value DESC;