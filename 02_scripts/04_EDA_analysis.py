# ==========================================================
# PROJECT 2
# SALES BUSINESS ANALYTICS
# LESSON 7 - EXPLORATORY DATA ANALYSIS
# ==========================================================

import pandas as pd
from pathlib import Path

print("="*60)
print("EXPLORATORY DATA ANALYSIS")
print("="*60)

# ==========================================================
# LOAD DATA
# ==========================================================

input_file = Path("01_data/02_processed/sales_cleaned.xlsx")

if not input_file.exists():
    print("Cleaned dataset not found.")
    exit()

df = pd.read_excel(input_file)

print("\nDataset Loaded Successfully!")

# ==========================================================
# KPI 1
# ==========================================================

total_sales = df["Sales"].sum()

print("\nTotal Sales")

print(f"₹ {total_sales:,.2f}")

# ==========================================================
# KPI 2
# ==========================================================

total_profit = df["Profit"].sum()

print("\nTotal Profit")

print(f"₹ {total_profit:,.2f}")

# ==========================================================
# KPI 3
# ==========================================================

average_sales = df["Sales"].mean()

print("\nAverage Sales Per Order")

print(f"₹ {average_sales:,.2f}")

# ==========================================================
# KPI 4
# ==========================================================

average_profit = df["Profit"].mean()

print("\nAverage Profit")

print(f"₹ {average_profit:,.2f}")

# ==========================================================
# KPI 5
# ==========================================================

total_orders = len(df)

print("\nTotal Orders")

print(total_orders)

# ==========================================================
# SALES BY REGION
# ==========================================================

sales_region = (
    df.groupby("Region")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nSales By Region")

print(sales_region)

# ==========================================================
# PROFIT BY REGION
# ==========================================================

profit_region = (
    df.groupby("Region")["Profit"]
    .sum()
    .sort_values(ascending=False)
)

print("\nProfit By Region")

print(profit_region)

# ==========================================================
# SALES BY PRODUCT CATEGORY
# ==========================================================

sales_category = (
    df.groupby("Product_Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nSales By Category")

print(sales_category)

# ==========================================================
# TOP 10 PRODUCTS
# ==========================================================

top_products = (
    df.groupby("Product_Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Products")

print(top_products)

# ==========================================================
# TOP SALES EXECUTIVES
# ==========================================================

top_salesperson = (
    df.groupby("Sales_Executive")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nSales Executive Performance")

print(top_salesperson)

# ==========================================================
# PAYMENT MODE ANALYSIS
# ==========================================================

payment = (
    df["Payment_Mode"]
    .value_counts()
)

print("\nPayment Mode")

print(payment)

# ==========================================================
# DELIVERY STATUS
# ==========================================================

delivery = (
    df["Delivery_Status"]
    .value_counts()
)

print("\nDelivery Status")

print(delivery)

# ==========================================================
# MONTHLY SALES
# ==========================================================

monthly_sales = (
    df.groupby("Month")["Sales"]
    .sum()
)

print("\nMonthly Sales")

print(monthly_sales)

# ==========================================================
# MONTHLY PROFIT
# ==========================================================

monthly_profit = (
    df.groupby("Month")["Profit"]
    .sum()
)

print("\nMonthly Profit")

print(monthly_profit)

# ==========================================================
# SAVE REPORT
# ==========================================================

output_folder = Path("03_reports")
output_folder.mkdir(parents=True, exist_ok=True)

report_file = output_folder / "EDA_Report.xlsx"

with pd.ExcelWriter(report_file) as writer:

    sales_region.to_excel(writer, sheet_name="Sales Region")

    profit_region.to_excel(writer, sheet_name="Profit Region")

    sales_category.to_excel(writer, sheet_name="Category")

    top_products.to_excel(writer, sheet_name="Top Products")

    top_salesperson.to_excel(writer, sheet_name="Sales Executive")

    payment.to_excel(writer, sheet_name="Payment Mode")

    delivery.to_excel(writer, sheet_name="Delivery Status")

    monthly_sales.to_excel(writer, sheet_name="Monthly Sales")

    monthly_profit.to_excel(writer, sheet_name="Monthly Profit")

print("\nEDA Report Saved Successfully!")

print(report_file.resolve())

print("\nEDA Completed Successfully!")