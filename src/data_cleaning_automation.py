
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
RAW = BASE / "data/raw_customer_sales.csv"
CLEAN = BASE / "data/cleaned_customer_sales.csv"

df = pd.read_csv(RAW)
before = len(df)

# Standardize column names
df.columns = (
    df.columns.str.strip()
    .str.replace(" ", "_", regex=False)
    .str.replace(r"[^A-Za-z0-9_]", "", regex=True)
)

# Initial quality checks
missing_before = df.isna().sum()
duplicates_before = int(df.duplicated().sum())

# Clean text columns
text_cols = ["CustomerID","Product","Category","Region","PaymentMethod"]
for col in text_cols:
    df[col] = df[col].astype("string").str.strip()

df["Category"] = df["Category"].str.lower().replace({
    "electronics": "Electronics",
    "home": "Home",
    "accessories": "Accessories"
})
df["Region"] = df["Region"].str.title().str.strip()
df["PaymentMethod"] = df["PaymentMethod"].str.upper().str.strip()
df["PaymentMethod"] = df["PaymentMethod"].replace({"CARD":"Card","UPI":"UPI","CASH":"Cash"})

# Dates
df["OrderDate"] = pd.to_datetime(df["OrderDate"], errors="coerce", dayfirst=False)

# Numeric cleanup
df["SalesAmount"] = (
    df["SalesAmount"].astype("string")
    .str.replace("₹", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.strip()
)
df["SalesAmount"] = pd.to_numeric(df["SalesAmount"], errors="coerce")
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")

# Remove duplicates
df = df.drop_duplicates().copy()

# Handle missing values
df["CustomerID"] = df["CustomerID"].fillna("Unknown")
df["Product"] = df["Product"].fillna("Unknown")
df["Category"] = df["Category"].fillna("Unknown")
df["Region"] = df["Region"].fillna("Unknown")
df["PaymentMethod"] = df["PaymentMethod"].fillna("Unknown")
df["Quantity"] = df["Quantity"].fillna(df["Quantity"].median())
df["SalesAmount"] = df["SalesAmount"].fillna(df["SalesAmount"].median())

# Invalid business values
invalid_sales = int((df["SalesAmount"] < 0).sum())
invalid_quantity = int((df["Quantity"] <= 0).sum())
df.loc[df["SalesAmount"] < 0, "SalesAmount"] = df["SalesAmount"].median()
df.loc[df["Quantity"] <= 0, "Quantity"] = 1

# Outlier detection using IQR
q1, q3 = df["SalesAmount"].quantile([0.25,0.75])
iqr = q3 - q1
lower, upper = q1 - 1.5*iqr, q3 + 1.5*iqr
outlier_mask = (df["SalesAmount"] < lower) | (df["SalesAmount"] > upper)
outliers = int(outlier_mask.sum())
df["SalesAmount"] = df["SalesAmount"].clip(lower, upper)

# Derived reporting fields
df["Month"] = df["OrderDate"].dt.to_period("M").astype("string")
df["Year"] = df["OrderDate"].dt.year
df["Quarter"] = df["OrderDate"].dt.quarter
df["SalesBand"] = pd.cut(
    df["SalesAmount"],
    bins=[-np.inf,2000,5000,np.inf],
    labels=["Low","Medium","High"]
)

# Quality report
after = len(df)
quality = pd.DataFrame({
    "Metric": [
        "Records Before Cleaning","Records After Cleaning",
        "Duplicates Removed","Missing Values Before Cleaning",
        "Invalid Negative Sales","Invalid Quantity Records",
        "Sales Outliers Capped"
    ],
    "Value": [
        before,after,duplicates_before,
        int(missing_before.sum()),invalid_sales,invalid_quantity,outliers
    ]
})
quality.to_csv(BASE/"reports/data_quality_report.csv", index=False)

# Summary report
summary = pd.DataFrame({
    "Metric": [
        "Total Revenue","Average Order Value","Total Orders",
        "Total Units Sold","Top Category","Top Region",
        "Top Product"
    ],
    "Value": [
        df["SalesAmount"].sum(),
        df["SalesAmount"].mean(),
        len(df),
        df["Quantity"].sum(),
        df.groupby("Category")["SalesAmount"].sum().idxmax(),
        df.groupby("Region")["SalesAmount"].sum().idxmax(),
        df.groupby("Product")["SalesAmount"].sum().idxmax()
    ]
})
summary.to_csv(BASE/"reports/summary_report.csv", index=False)

# Clean dataset
df.to_csv(CLEAN, index=False)

# Visualizations
viz = BASE/"visualizations"
plt.figure(figsize=(9,5))
missing_before[missing_before>0].sort_values(ascending=False).plot(kind="bar")
plt.title("Missing Values Before Cleaning")
plt.ylabel("Missing Cells")
plt.tight_layout()
plt.savefig(viz/"missing_values.png", dpi=180)
plt.close()

cat_sales = df.groupby("Category")["SalesAmount"].sum().sort_values(ascending=False)
plt.figure(figsize=(9,5))
cat_sales.plot(kind="bar")
plt.title("Sales by Category")
plt.ylabel("Sales")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(viz/"sales_by_category.png", dpi=180)
plt.close()

monthly = df.dropna(subset=["OrderDate"]).groupby("Month")["SalesAmount"].sum()
plt.figure(figsize=(11,5))
monthly.plot(marker="o")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(viz/"monthly_sales.png", dpi=180)
plt.close()

region_sales = df.groupby("Region")["SalesAmount"].sum().sort_values(ascending=False)
plt.figure(figsize=(8,5))
region_sales.plot(kind="bar")
plt.title("Sales by Region")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig(viz/"sales_by_region.png", dpi=180)
plt.close()

# HTML automated report
top_cat = cat_sales.index[0]
top_region = region_sales.index[0]
html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>Automated Data Quality & Sales Report</title>
<style>
body{{font-family:Arial,sans-serif;margin:40px;background:#f7f7f7}}
.card{{background:white;padding:20px;margin:15px 0;border-radius:8px}}
table{{border-collapse:collapse;width:100%}}th,td{{border:1px solid #ddd;padding:8px;text-align:left}}
img{{max-width:900px;width:100%;margin:10px 0}}
</style></head><body>
<h1>Automated Data Quality & Sales Report</h1>
<div class="card"><h2>Data Quality</h2>{quality.to_html(index=False)}</div>
<div class="card"><h2>Business Summary</h2>{summary.to_html(index=False)}</div>
<div class="card"><h2>Key Insight</h2>
<p><b>{top_cat}</b> is the highest-revenue category and <b>{top_region}</b> is the highest-revenue region.</p>
<p>Cleaning removed duplicates, handled missing values, standardized inconsistent text, converted dates/numbers, and capped extreme sales outliers using the IQR method.</p></div>
<div class="card"><h2>Visual Summaries</h2>
<img src="../visualizations/missing_values.png"><br>
<img src="../visualizations/sales_by_category.png"><br>
<img src="../visualizations/monthly_sales.png"><br>
<img src="../visualizations/sales_by_region.png">
</div>
</body></html>"""
(BASE/"reports/automated_report.html").write_text(html, encoding="utf-8")

print("Automation completed.")
print(quality.to_string(index=False))
print("\nSummary:")
print(summary.to_string(index=False))
