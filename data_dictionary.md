\# Bluestock Mutual Fund Analytics — Data Dictionary



\## Project Overview

This document describes the 10 cleaned datasets used for mutual fund analytics. The data is stored as CSV files in `data/processed/` and loaded into the SQLite database `bluestock\_mf.db`.



\## 1. Fund Master

\*\*File:\*\* `fund\_master\_cleaned.csv`  

\*\*Table:\*\* `fund\_master`



Contains the master details of mutual fund schemes.



\- `amfi\_code`: Scheme identifier.

\- `fund\_house`: Mutual fund company.

\- `scheme\_name`: Name of the scheme.

\- `category`: Scheme category.

\- `sub\_category`: Scheme subcategory.

\- `plan`: Investment plan.

\- `launch\_date`: Scheme launch date.

\- `benchmark`: Reference market index.

\- `expense\_ratio\_pct`: Expense ratio percentage.

\- `exit\_load\_pct`: Exit load percentage.

\- `min\_sip\_amount`: Minimum SIP investment.

\- `min\_lumpsum\_amount`: Minimum lump-sum investment.

\- `fund\_manager`: Scheme fund manager.

\- `risk\_category`: Risk classification.

\- `sebi\_category\_code`: SEBI category code.



\## 2. NAV History

\*\*File:\*\* `nav\_history\_cleaned.csv`  

\*\*Table:\*\* `nav\_history`



Contains historical Net Asset Value records.



\- `amfi\_code`: Scheme identifier.

\- `date`: NAV record date.

\- `nav`: Net Asset Value.



\## 3. AUM by Fund House

\*\*File:\*\* `aum\_cleaned.csv`  

\*\*Table:\*\* `aum`



Contains assets under management by fund house and date.



\- `date`: Reporting date.

\- `fund\_house`: Mutual fund company.

\- `aum\_lakh\_crore`: AUM in lakh crore units.

\- `aum\_crore`: AUM in crore units.

\- `num\_schemes`: Number of schemes.



\## 4. Monthly SIP Inflows

\*\*File:\*\* `sip\_inflows\_cleaned.csv`  

\*\*Table:\*\* `sip\_inflows`



Contains monthly Systematic Investment Plan statistics.



\- `month`: Reporting month.

\- `sip\_inflow\_crore`: Monthly SIP inflow in crore rupees.

\- `active\_sip\_accounts\_crore`: Active SIP accounts in crore.

\- `new\_sip\_accounts\_lakh`: New SIP accounts in lakh.

\- `sip\_aum\_lakh\_crore`: SIP AUM in lakh crore.

\- `yoy\_growth\_pct`: Year-over-year growth percentage.



\## 5. Category Inflows

\*\*File:\*\* `category\_inflows\_cleaned.csv`  

\*\*Table:\*\* `category\_inflows`



Contains net investment inflows grouped by category and month.



\- `month`: Reporting month.

\- `category`: Mutual fund category.

\- `net\_inflow\_crore`: Net inflow in crore rupees.



\## 6. Industry Folio Count

\*\*File:\*\* `industry\_folio\_cleaned.csv`  

\*\*Table:\*\* `industry\_folio`



Contains mutual fund investor folio statistics.



\- `month`: Reporting month.

\- `total\_folios\_crore`: Total folios in crore.

\- `equity\_folios\_crore`: Equity folios in crore.

\- `debt\_folios\_crore`: Debt folios in crore.

\- `hybrid\_folios\_crore`: Hybrid folios in crore.

\- `others\_folios\_crore`: Other folios in crore.



\## 7. Scheme Performance

\*\*File:\*\* `scheme\_performance\_cleaned.csv`  

\*\*Table:\*\* `scheme\_performance`



Contains scheme returns and risk metrics.



\- `amfi\_code`: Scheme identifier.

\- `scheme\_name`: Scheme name.

\- `fund\_house`: Mutual fund company.

\- `category`: Scheme category.

\- `plan`: Investment plan.

\- `return\_1yr\_pct`: One-year return percentage.

\- `return\_3yr\_pct`: Three-year return percentage.

\- `return\_5yr\_pct`: Five-year return percentage.

\- `benchmark\_3yr\_pct`: Benchmark three-year return.

\- `alpha`: Performance relative to expected return.

\- `beta`: Sensitivity to market movements.

\- `sharpe\_ratio`: Risk-adjusted return measure.

\- `sortino\_ratio`: Downside-risk-adjusted return measure.

\- `std\_dev\_ann\_pct`: Annualized standard deviation percentage.

\- `max\_drawdown\_pct`: Maximum observed peak-to-trough decline.

\- `aum\_crore`: Assets under management in crore.

\- `expense\_ratio\_pct`: Expense ratio percentage.

\- `morningstar\_rating`: Morningstar rating.

\- `risk\_grade`: Risk grade.



\## 8. Investor Transactions

\*\*File:\*\* `investor\_transactions\_cleaned.csv`  

\*\*Table:\*\* `investor\_transactions`



Contains transaction records and associated investor attributes.



\- `investor\_id`: Investor identifier.

\- `transaction\_date`: Transaction date.

\- `amfi\_code`: Scheme identifier.

\- `transaction\_type`: Type of transaction.

\- `amount\_inr`: Transaction amount in rupees.

\- `state`: State.

\- `city`: City.

\- `city\_tier`: City classification.

\- `age\_group`: Investor age group.

\- `gender`: Gender category as provided in the source.

\- `annual\_income\_lakh`: Annual income in lakh.

\- `payment\_mode`: Payment method.

\- `kyc\_status`: KYC verification status.



\## 9. Portfolio Holdings

\*\*File:\*\* `portfolio\_holdings\_cleaned.csv`  

\*\*Table:\*\* `portfolio\_holdings`



Contains stock-level holdings in mutual fund portfolios.



\- `amfi\_code`: Scheme identifier.

\- `stock\_symbol`: Stock ticker.

\- `stock\_name`: Company or stock name.

\- `sector`: Industry sector.

\- `weight\_pct`: Portfolio weight percentage.

\- `market\_value\_cr`: Holding market value in crore.

\- `current\_price\_inr`: Current stock price in rupees.

\- `portfolio\_date`: Portfolio reporting date.



\## 10. Benchmark Indices

\*\*File:\*\* `benchmark\_indices\_cleaned.csv`  

\*\*Table:\*\* `benchmark\_indices`



Contains historical benchmark index closing values.



\- `date`: Index observation date.

\- `index\_name`: Benchmark index name.

\- `close\_value`: Index closing value.



\## Data Cleaning Notes

\- Column names were standardized.

\- Dates and numeric fields were converted to appropriate formats.

\- Rows missing required fields were removed.

\- Duplicate records were removed according to dataset-specific rules.

\- Cleaned datasets were saved separately from the raw source files.



\## Database

\*\*Database file:\*\* `bluestock\_mf.db`  

\*\*Schema file:\*\* `schema.sql`  

\*\*Analytical queries:\*\* `queries.sql`

