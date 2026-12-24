import pandas as pd

holdings = pd.read_csv('data/processed/portfolio_holdings_cleaned.csv')
funds = pd.read_csv('data/processed/scheme_performance_cleaned.csv')

holdings['weight_pct'] = pd.to_numeric(
    holdings['weight_pct'], errors='coerce'
)
holdings = holdings.dropna(subset=['amfi_code', 'sector', 'weight_pct'])

sector_weights = holdings.groupby(
    ['amfi_code', 'sector']
)['weight_pct'].sum().reset_index()

sector_weights['weight_fraction'] = sector_weights['weight_pct'] / 100

hhi = sector_weights.groupby('amfi_code')['weight_fraction'].apply(
    lambda x: (x ** 2).sum()
).reset_index(name='sector_hhi')

result = hhi.merge(
    funds[['amfi_code', 'scheme_name', 'category']],
    on='amfi_code',
    how='left'
)

result = result.sort_values('sector_hhi', ascending=False)
result.to_csv('reports/sector_hhi_report.csv', index=False)

print(result[['scheme_name', 'category', 'sector_hhi']].head(10).to_string(index=False))
print('\nSaved: reports/sector_hhi_report.csv')
