# Data Cleaning & Reporting Automation

A portfolio-ready Python automation project that transforms intentionally messy sales data into a clean, analysis-ready dataset and automatically generates data-quality reports, business summaries, visualizations, and an HTML report.

## Features
- Missing-value detection and imputation
- Duplicate detection and removal
- Inconsistent text/category standardization
- Date parsing and numeric conversion
- Invalid sales/quantity handling
- IQR-based outlier detection and capping
- Automated data-quality report
- Automated business KPI summary
- Automated visualizations
- Automated HTML report
- Power BI-ready cleaned dataset

## Tech Stack
Python, Pandas, NumPy, Matplotlib, Jupyter Notebook, Power BI

## Project Structure
```text
Data-Cleaning-Reporting-Automation/
├── data/
│   ├── raw_customer_sales.csv
│   └── cleaned_customer_sales.csv
├── reports/
│   ├── data_quality_report.csv
│   ├── summary_report.csv
│   └── automated_report.html
├── visualizations/
│   ├── missing_values.png
│   ├── sales_by_category.png
│   ├── monthly_sales.png
│   └── sales_by_region.png
├── src/
│   └── data_cleaning_automation.py
├── notebooks/
│   └── data_cleaning_analysis.ipynb
├── POWER_BI_GUIDE.md
├── README.md
├── requirements.txt
└── .gitignore
```

## Run the automation
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python src/data_cleaning_automation.py
```

## Output
Every run creates/updates:
- `data/cleaned_customer_sales.csv`
- `reports/data_quality_report.csv`
- `reports/summary_report.csv`
- `reports/automated_report.html`
- charts in `visualizations/`

## Business Value
The workflow reduces repetitive manual cleaning and reporting work. It can be adapted to recurring sales, customer, finance, inventory, or operations reports.

## Resume Description
**Data Cleaning & Reporting Automation** — Developed a Python-based automated preprocessing and reporting pipeline that detects and handles missing values, duplicates, inconsistent categories, invalid records, data types, and outliers. Automated data-quality checks, KPI summaries, visualizations, HTML reporting, and dashboard-ready outputs.

## Note
The raw dataset is intentionally messy and synthetic so the project can demonstrate cleaning and automation techniques safely.
