import pandas as pd
import os

# Base path
BASE_DIR = os.path.dirname(__file__)

# Correct dataset path
file_path = os.path.join(BASE_DIR, "../data/sales_data.csv")

df = pd.read_csv(file_path)

print(df.head())

# Total revenue
total_revenue = df["revenue"].sum()
print("Total Revenue:", total_revenue)

# Revenue by product
product_sales = df.groupby("product")["revenue"].sum().sort_values(ascending=False)
print("\nRevenue by Product:\n", product_sales)

# Revenue by region
region_sales = df.groupby("region")["revenue"].sum()
print("\nRevenue by Region:\n", region_sales)

# Top orders
top_orders = df.sort_values(by="revenue", ascending=False).head(10)
print("\nTop Orders:\n", top_orders)