# ==========================================================
# SALES BUSINESS ANALYTICS
# ==========================================================

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

print("=" * 60)
print("DATA VISUALIZATION")
print("=" * 60)

# ==========================================================
# LOAD DATA
# ==========================================================

input_file = Path("01_data/02_processed/sales_cleaned.xlsx")

if not input_file.exists():
    print("Cleaned dataset not found.")
    exit()

df = pd.read_excel(input_file)

print("Dataset Loaded Successfully!")

# ==========================================================
# CREATE IMAGE FOLDER
# ==========================================================

image_folder = Path("03_reports/02_images")
image_folder.mkdir(parents=True, exist_ok=True)

# ==========================================================
# MONTH ORDER
# ==========================================================

month_order = [
    "January","February","March","April","May","June",
    "July","August","September","October","November","December"
]

df["Month"] = pd.Categorical(
    df["Month"],
    categories=month_order,
    ordered=True
)

# ==========================================================
# CHART 1 - MONTHLY SALES
# ==========================================================

monthly_sales = df.groupby("Month")["Sales"].sum()

plt.figure(figsize=(10,5))
plt.plot(monthly_sales.index, monthly_sales.values, marker="o")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(image_folder / "01_monthly_sales.png")
plt.close()

# ==========================================================
# CHART 2 - SALES BY REGION
# ==========================================================

sales_region = df.groupby("Region")["Sales"].sum()

plt.figure(figsize=(8,5))
plt.bar(sales_region.index, sales_region.values)
plt.title("Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.tight_layout()
plt.savefig(image_folder / "02_sales_region.png")
plt.close()

# ==========================================================
# CHART 3 - PROFIT BY REGION
# ==========================================================

profit_region = df.groupby("Region")["Profit"].sum()

plt.figure(figsize=(8,5))
plt.bar(profit_region.index, profit_region.values)
plt.title("Profit by Region")
plt.xlabel("Region")
plt.ylabel("Profit")
plt.tight_layout()
plt.savefig(image_folder / "03_profit_region.png")
plt.close()

# ==========================================================
# CHART 4 - CATEGORY SALES
# ==========================================================

category_sales = df.groupby("Product_Category")["Sales"].sum()

plt.figure(figsize=(8,5))
plt.bar(category_sales.index, category_sales.values)
plt.title("Sales by Category")
plt.xticks(rotation=20)
plt.tight_layout()
plt.savefig(image_folder / "04_category_sales.png")
plt.close()

# ==========================================================
# CHART 5 - PAYMENT MODE
# ==========================================================

payment = df["Payment_Mode"].value_counts()

plt.figure(figsize=(6,6))
plt.pie(payment.values, labels=payment.index, autopct="%1.1f%%")
plt.title("Payment Mode Distribution")
plt.tight_layout()
plt.savefig(image_folder / "05_payment_mode.png")
plt.close()

# ==========================================================
# CHART 6 - DELIVERY STATUS
# ==========================================================

delivery = df["Delivery_Status"].value_counts()

plt.figure(figsize=(6,6))
plt.pie(delivery.values, labels=delivery.index, autopct="%1.1f%%")
plt.title("Delivery Status")
plt.tight_layout()
plt.savefig(image_folder / "06_delivery_status.png")
plt.close()

# ==========================================================
# CHART 7 - TOP PRODUCTS
# ==========================================================

top_products = (
    df.groupby("Product_Name")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(10,6))
plt.bar(top_products.index, top_products.values)
plt.title("Top 10 Products")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(image_folder / "07_top_products.png")
plt.close()

# ==========================================================
# CHART 8 - SALES EXECUTIVE
# ==========================================================

executive = (
    df.groupby("Sales_Executive")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10,6))
plt.bar(executive.index, executive.values)
plt.title("Sales Executive Performance")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(image_folder / "08_sales_executive.png")
plt.close()

print("\nAll charts created successfully!")

print("\nSaved Location:")
print(image_folder.resolve())