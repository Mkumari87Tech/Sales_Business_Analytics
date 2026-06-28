# ==========================================
# PROJECT 2
# SALES BUSINESS ANALYTICS
# DATASET GENERATOR
# ==========================================

import pandas as pd
import random
from faker import Faker
from datetime import datetime, timedelta


fake = Faker("en_IN")

print("Libraries Imported Successfully")

# ==========================================
# REGIONS
# ==========================================

regions = [
    "North",
    "South",
    "East",
    "West"
]

# ==========================================
# CITIES
# ==========================================

cities = {
    "North": ["Delhi", "Lucknow", "Chandigarh"],
    "South": ["Bengaluru", "Chennai", "Hyderabad"],
    "East": ["Kolkata", "Patna", "Bhubaneswar"],
    "West": ["Mumbai", "Pune", "Ahmedabad"]
}

# ==========================================
# PRODUCT CATEGORIES
# ==========================================

categories = {
    "Electronics": [
        "Laptop",
        "Smartphone",
        "Tablet",
        "Smart Watch"
    ],

    "Furniture": [
        "Office Chair",
        "Study Table",
        "Cupboard",
        "Sofa"
    ],

    "Office Supplies": [
        "Notebook",
        "Printer Paper",
        "Marker",
        "Pen"
    ]
}

# ==========================================
# PRODUCT PRICE & COST
# ==========================================

product_details = {
    "Laptop": {"price": 55000, "cost": 45000},
    "Smartphone": {"price": 25000, "cost": 20000},
    "Tablet": {"price": 18000, "cost": 14500},
    "Smart Watch": {"price": 7000, "cost": 5000},

    "Office Chair": {"price": 6500, "cost": 4800},
    "Study Table": {"price": 9000, "cost": 7000},
    "Cupboard": {"price": 15000, "cost": 12000},
    "Sofa": {"price": 25000, "cost": 19000},

    "Notebook": {"price": 120, "cost": 70},
    "Printer Paper": {"price": 350, "cost": 250},
    "Marker": {"price": 60, "cost": 35},
    "Pen": {"price": 20, "cost": 8}
}

sales_executives = [
    "Ram Kumar",
    "Pritam Singh",
    "Aman Verma",
    "Sneha Richard",
    "Ankit Ganguly",
    "supriya Das",
    "Nehal Patel",
    "Vikram Kumar",
    "Aryan Mehta",
    "Pratik Jain"
]

payment_modes = [
    "Cash",
    "UPI",
    "Credit Card",
    "Debit Card",
    "Net Banking"
]

delivery_status = [
    "Delivered",
    "Pending",
    "Cancelled"
]

discount_options = [
    0,
    5,
    10,
    15,
    20
]

customers = []

for i in range(100):
    customers.append(fake.name())


# ==========================================
# FUNCTION TO GENERATE ONE SALES ORDER
# ==========================================

def generate_order(order_number):

    order_id = f"ORD{order_number:05d}"

    start_date = datetime(2025, 1, 1)

    order_date = start_date + timedelta(
        days=random.randint(0, 364)
    )

    region = random.choice(regions)

    city = random.choice(cities[region])

    customer = random.choice(customers)

    category = random.choice(list(categories.keys()))

    product = random.choice(categories[category])

    quantity = random.randint(1, 5)

    unit_price = product_details[product]["price"]

    cost_price = product_details[product]["cost"]

    discount = random.choice(discount_options)

    sales = quantity * unit_price

    sales_after_discount = sales - (sales * discount / 100)

    total_cost = quantity * cost_price

    profit = sales_after_discount - total_cost

    sales_exec = random.choice(sales_executives)

    payment = random.choice(payment_modes)

    delivery = random.choice(delivery_status)

    return {
        "Order_ID": order_id,
        "Order_Date": order_date,
        "Customer_Name": customer,
        "Region": region,
        "City": city,
        "Product_Category": category,
        "Product_Name": product,
        "Quantity": quantity,
        "Unit_Price": unit_price,
        "Discount": discount,
        "Sales": round(sales_after_discount, 2),
        "Cost": total_cost,
        "Profit": round(profit, 2),
        "Sales_Executive": sales_exec,
        "Payment_Mode": payment,
        "Delivery_Status": delivery
    }

# ==========================================================
# GENERATE COMPLETE SALES DATASET
# ==========================================================

print("\nGenerating Sales Dataset... Please wait...\n")

# Empty list to store all orders
sales_data = []

# Generate 5000 sales orders
for i in range(1, 5001):
    sales_data.append(generate_order(i))

print("5000 Sales Orders Generated Successfully!")

# ==========================================================
# CONVERT TO PANDAS DATAFRAME
# ==========================================================

df = pd.DataFrame(sales_data)

# ==========================================================
# DISPLAY FIRST FIVE RECORDS
# ==========================================================

print("\n==============================")
print("FIRST FIVE RECORDS")
print("==============================")
print(df.head())

# ==========================================================
# DATASET INFORMATION
# ==========================================================

print("\n==============================")
print("DATASET INFORMATION")
print("==============================")
df.info()

# ==========================================================
# DATASET SHAPE
# ==========================================================

print("\n==============================")
print("DATASET SHAPE")
print("==============================")
print(df.shape)

# ==========================================================
# BASIC STATISTICS
# ==========================================================

print("\n==============================")
print("BASIC STATISTICS")
print("==============================")
print(df.describe(include="all"))

# ==========================================================
# CREATE FILE PATHS
# ==========================================================

excel_path = "01_data/01_raw/sales_data.xlsx"
csv_path = "01_data/01_raw/sales_data.csv"

# ==========================================================
# SAVE DATASET
# ==========================================================

df.to_excel(excel_path, index=False)
df.to_csv(csv_path, index=False)

# ==========================================================
# SUCCESS MESSAGE
# ==========================================================

print("\n==============================")
print("DATASET CREATED SUCCESSFULLY")
print("==============================")

print(f"\nExcel File Saved : {excel_path}")
print(f"CSV File Saved   : {csv_path}")

print("\nProject Step Completed Successfully!")