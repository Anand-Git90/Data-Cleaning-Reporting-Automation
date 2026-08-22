# Power BI Dashboard Guide

Import `data/cleaned_customer_sales.csv` into Power BI.

## KPI Cards
- Total Revenue
- Total Orders
- Average Order Value
- Total Units Sold

## Recommended Visuals
1. Sales by Category — column chart
2. Monthly Sales — line chart
3. Sales by Region — bar chart
4. Payment Method — donut/bar chart
5. Product Performance — bar chart

## Slicers
- Year
- Quarter
- Month
- Category
- Region
- PaymentMethod
- SalesBand

## Data Quality Page
Import `reports/data_quality_report.csv` and show:
- Records Before Cleaning
- Records After Cleaning
- Duplicates Removed
- Missing Values Before Cleaning
- Invalid Negative Sales
- Invalid Quantity Records
- Sales Outliers Capped

## Suggested Dashboard Title
Data Quality & Automated Sales Reporting

## Refresh Workflow
Replace `data/raw_customer_sales.csv` with the newest source file and run:
```bash
python src/data_cleaning_automation.py
```
Then refresh the Power BI dataset using the newly generated cleaned CSV.
