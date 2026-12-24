Mutual Fund Analytics

Project Overview

This project analyzes mutual fund datasets and fetches live Net Asset Value (NAV) data using the MFAPI.

Technologies Used

- Python
- Pandas
- NumPy
- Requests
- Matplotlib
- Seaborn

Project Structure

- "data/raw" – Raw CSV datasets and fetched NAV data
- "data/processed" – Cleaned and processed datasets
- "notebooks" – Data analysis notebooks
- "sql" – SQL scripts
- "dashboard" – Dashboard files
- "reports" – Project reports

Data Ingestion

The "data_ingestion.py" script loads CSV datasets and displays their dimensions, column types, sample records, and missing values.

The "live_nav_fetch.py" script fetches NAV data for five mutual fund schemes and saves the results as CSV files.

Status

Project setup and initial data ingestion completed.
