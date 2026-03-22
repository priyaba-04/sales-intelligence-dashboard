import pandas as pd
import numpy as np
import os

BASE_DIR = os.path.dirname(__file__)
data_path = os.path.join(BASE_DIR, "../data")
os.makedirs(data_path, exist_ok=True)

np.random.seed(42)
n = 2000

data = {
    "price": np.random.randint(500, 50000, n),
    "quantity": np.random.randint(1, 5, n),
    "customer_age": np.random.randint(18, 65, n),
    "month": np.random.randint(1, 13, n),
    "product": np.random.choice(["Laptop", "Phone", "Tablet", "Headphones"], n),
    "region": np.random.choice(["North", "South", "East", "West"], n),
}

df = pd.DataFrame(data)

# smarter revenue logic
df["revenue"] = (
    df["price"] * df["quantity"]
    + (df["month"] * 100)
    + (df["customer_age"] * 10)
    + np.random.randint(-3000, 3000, n)
)

file_path = os.path.join(data_path, "sales_data.csv")
df.to_csv(file_path, index=False)

print("✅ Dataset created:", file_path)