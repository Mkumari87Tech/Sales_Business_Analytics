# ==========================================================
# SALES BUSINESS ANALYTICS
# ==========================================================

import pandas as pd
from pathlib import Path

print("="*60)
print("DATA CLEANING STARTED")
print("="*60)

# ==========================================================
# LOAD DATASET
# ==========================================================

input_file = Path("01_data/02_processed/sales_validated.xlsx")

if not input_file.exists():
    print("ERROR : Validated dataset not found.")
    exit()

df = pd.read_excel(input_file)

print("\nDataset Loaded Successfully!")

# ==========================================================
# ORIGINAL SHAPE
# ==========================================================

print("\nOriginal Shape :", df.shape)

# ==========================================================
# REMOVE DUPLICATES
# ==========================================================

duplicates = df.duplicated().sum()

print("\nDuplicate Records Found :", duplicates)

df = df.drop_duplicates()

print("Duplicate Records Removed.")

# ==========================================================
# HANDLE MISSING VALUES
# ==========================================================

print("\nMissing Values Before Cleaning")

print(df.isnull().sum())

# Fill missing text values

text_columns = [
    "Customer_Name",
    "Region",
    "City",
    "Product_Category",
    "Product_Name",
    "Sales_Executive",
    "Payment_Mode",
    "Delivery_Status"
]

for column in text_columns:
    df[column] = df[column].fillna("Unknown")

# Fill missing numeric values

numeric_columns = [
    "Quantity",
    "Unit_Price",
    "Discount",
    "Sales",
    "Cost",
    "Profit"
]

for column in numeric_columns:
    df[column] = df[column].fillna(df[column].median())

print("\nMissing Values After Cleaning")

print(df.isnull().sum())

# ==========================================================
# REMOVE EXTRA SPACES
# ==========================================================

for column in text_columns:
    df[column] = df[column].astype(str).str.strip()

# ==========================================================
# STANDARDIZE TEXT
# ==========================================================

df["Region"] = df["Region"].str.title()
df["City"] = df["City"].str.title()
df["Product_Category"] = df["Product_Category"].str.title()
df["Product_Name"] = df["Product_Name"].str.title()
df["Sales_Executive"] = df["Sales_Executive"].str.title()
df["Payment_Mode"] = df["Payment_Mode"].str.title()
df["Delivery_Status"] = df["Delivery_Status"].str.title()

# ==========================================================
# CONVERT DATE
# ==========================================================

df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# ==========================================================
# CREATE NEW BUSINESS COLUMNS
# ==========================================================

df["Year"] = df["Order_Date"].dt.year
df["Month"] = df["Order_Date"].dt.month_name()
df["Quarter"] = df["Order_Date"].dt.quarter
df["Weekday"] = df["Order_Date"].dt.day_name()

# Profit Percentage

df["Profit_Percentage"] = (
    df["Profit"] / df["Sales"] * 100
).round(2)

# ==========================================================
# FINAL SHAPE
# ==========================================================

print("\nFinal Shape :", df.shape)

# ==========================================================
# SAVE CLEANED DATASET
# ==========================================================

output_folder = Path("01_data/02_processed")
output_folder.mkdir(parents=True, exist_ok=True)

output_file = output_folder / "sales_cleaned.xlsx"

df.to_excel(output_file, index=False)

print("\nCleaned Dataset Saved Successfully!")

print(output_file.resolve())

print("\nDATA CLEANING COMPLETED")