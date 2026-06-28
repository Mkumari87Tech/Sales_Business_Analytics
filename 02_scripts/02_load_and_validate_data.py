# ==========================================================
# SALES BUSINESS ANALYTICS
# ==========================================================

# ==========================
# IMPORT LIBRARIES
# ==========================

import pandas as pd
from pathlib import Path

print("=" * 60)
print("SALES DATA VALIDATION STARTED")
print("=" * 60)

# ==========================
# DEFINE FILE PATH
# ==========================

input_file = Path("01_data/01_raw/sales_data.xlsx")

# Check if file exists
if not input_file.exists():
    print("\nERROR: sales_data.xlsx not found!")
    print("Expected Location:")
    print(input_file.resolve())
    exit()

# ==========================
# LOAD DATASET
# ==========================

df = pd.read_excel(input_file)

print("\nDataset Loaded Successfully!")

# ==========================
# DISPLAY FIRST 10 RECORDS
# ==========================

print("\n" + "=" * 60)
print("FIRST 10 RECORDS")
print("=" * 60)

print(df.head(10))

# ==========================
# LAST 10 RECORDS
# ==========================

print("\n" + "=" * 60)
print("LAST 10 RECORDS")
print("=" * 60)

print(df.tail(10))

# ==========================
# DATASET SHAPE
# ==========================

print("\n" + "=" * 60)
print("DATASET SHAPE")
print("=" * 60)

rows, columns = df.shape

print(f"Rows    : {rows}")
print(f"Columns : {columns}")

# ==========================
# COLUMN NAMES
# ==========================

print("\n" + "=" * 60)
print("COLUMN NAMES")
print("=" * 60)

for column in df.columns:
    print(column)

# ==========================
# DATASET INFORMATION
# ==========================

print("\n" + "=" * 60)
print("DATASET INFORMATION")
print("=" * 60)

df.info()

# ==========================
# MISSING VALUES
# ==========================

print("\n" + "=" * 60)
print("MISSING VALUES")
print("=" * 60)

print(df.isnull().sum())

# ==========================
# DUPLICATE RECORDS
# ==========================

print("\n" + "=" * 60)
print("DUPLICATE RECORDS")
print("=" * 60)

duplicates = df.duplicated().sum()

print(f"Duplicate Rows : {duplicates}")

# ==========================
# DATA TYPES
# ==========================

print("\n" + "=" * 60)
print("DATA TYPES")
print("=" * 60)

print(df.dtypes)

# ==========================
# UNIQUE REGIONS
# ==========================

print("\n" + "=" * 60)
print("REGIONS")
print("=" * 60)

print(df["Region"].unique())

# ==========================
# PRODUCT CATEGORIES
# ==========================

print("\n" + "=" * 60)
print("PRODUCT CATEGORIES")
print("=" * 60)

print(df["Product_Category"].unique())

# ==========================
# PAYMENT MODES
# ==========================

print("\n" + "=" * 60)
print("PAYMENT MODES")
print("=" * 60)

print(df["Payment_Mode"].unique())

# ==========================
# DELIVERY STATUS
# ==========================

print("\n" + "=" * 60)
print("DELIVERY STATUS")
print("=" * 60)

print(df["Delivery_Status"].unique())

# ==========================
# SUMMARY STATISTICS
# ==========================

print("\n" + "=" * 60)
print("NUMERICAL SUMMARY")
print("=" * 60)

print(df.describe())

# ==========================
# CREATE OUTPUT FOLDER
# ==========================

output_folder = Path("01_data/02_processed")
output_folder.mkdir(parents=True, exist_ok=True)

# ==========================
# SAVE VALIDATED DATA
# ==========================

output_file = output_folder / "sales_validated.xlsx"

df.to_excel(output_file, index=False)

print("\nValidated Dataset Saved Successfully!")

# ==========================
# PROJECT SUMMARY
# ==========================

print("\n" + "=" * 60)
print("VALIDATION SUMMARY")
print("=" * 60)

print(f"Total Records        : {len(df)}")
print(f"Total Columns        : {len(df.columns)}")
print(f"Missing Values       : {df.isnull().sum().sum()}")
print(f"Duplicate Records    : {duplicates}")

print("\nValidated File Saved At:")
print(output_file.resolve())

print("\nProject Step Completed Successfully!")

print("=" * 60)
print("END OF VALIDATION")
print("=" * 60)