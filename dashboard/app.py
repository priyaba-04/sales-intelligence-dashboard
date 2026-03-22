import streamlit as st
import pandas as pd
import joblib
import os
import plotly.express as px


BASE_DIR = os.path.dirname(__file__)
data_path = os.path.join(BASE_DIR, "../data/sales_data.csv")

df = pd.read_csv(data_path)

st.title("📊 AI Sales Intelligence Dashboard")

# ================= KPI =================
col1, col2, col3 = st.columns(3)
col1.metric("💰 Total Revenue", f"₹{df['revenue'].sum():,.0f}")
col2.metric("📦 Orders", len(df))
col3.metric("📈 Avg Revenue", f"₹{df['revenue'].mean():,.0f}")

# ================= Charts =================
st.subheader("📊 Revenue by Product")
fig = px.bar(df.groupby("product")["revenue"].sum().reset_index(),
             x="product", y="revenue")
st.plotly_chart(fig, use_container_width=True)

st.subheader("🌍 Revenue by Region")
fig2 = px.pie(df, names="region", values="revenue")
st.plotly_chart(fig2, use_container_width=True)

# ================= Prediction =================
st.header("🔮 Sales Prediction")

price = st.number_input("Price", 500, 50000, 5000)
quantity = st.number_input("Quantity", 1, 5, 2)
age = st.slider("Customer Age", 18, 65, 30)
month = st.slider("Month", 1, 12, 6)

product = st.selectbox("Product", ["Laptop", "Phone", "Tablet", "Headphones"])
region = st.selectbox("Region", ["North", "South", "East", "West"])

input_data = pd.DataFrame([{
    "price": price,
    "quantity": quantity,
    "customer_age": age,
    "month": month
}])

for col in features:
    if col.startswith("product_"):
        input_data[col] = 1 if col == f"product_{product}" else 0
    elif col.startswith("region_"):
        input_data[col] = 1 if col == f"region_{region}" else 0
    else:
        if col not in input_data.columns:
            input_data[col] = 0

input_data = input_data[features]

if st.button("Predict Revenue"):
    pred = model.predict(input_data)[0]
    st.success(f"💰 Predicted Revenue: ₹{pred:,.0f}")

# ================= Feature Importance =================
try:
    fi = pd.read_csv(os.path.join(BASE_DIR, "../analysis/feature_importance.csv"))
    st.subheader("🔍 Feature Importance")

    fig3 = px.bar(fi.head(10), x="Importance", y="Feature", orientation="h")
    st.plotly_chart(fig3, use_container_width=True)
except:
    st.info("Feature importance not available for this model")