import streamlit as st
import pandas as pd
import joblib
import os
import plotly.express as px

# ================= PATH SETUP =================
BASE_DIR = os.path.dirname(__file__)

data_path = os.path.join(BASE_DIR, "../data/sales_data.csv")
model_path = os.path.join(BASE_DIR, "../analysis/model.pkl")
features_path = os.path.join(BASE_DIR, "../analysis/features.pkl")

# ================= LOAD FILES =================
df = pd.read_csv(data_path)

# Load model safely
try:
    model = joblib.load(model_path)
    features = joblib.load(features_path)
except:
    st.error("❌ Model or features file not found. Run model.py first.")
    st.stop()

# ================= TITLE =================
st.title("📊 AI Sales Intelligence Dashboard")

# ================= KPI =================
col1, col2, col3 = st.columns(3)
col1.metric("💰 Total Revenue", f"₹{df['revenue'].sum():,.0f}")
col2.metric("📦 Orders", len(df))
col3.metric("📈 Avg Revenue", f"₹{df['revenue'].mean():,.0f}")

# ================= CHARTS =================
st.subheader("📊 Revenue by Product")
fig = px.bar(
    df.groupby("product")["revenue"].sum().reset_index(),
    x="product", y="revenue"
)
st.plotly_chart(fig, width="stretch")

st.subheader("🌍 Revenue by Region")
fig2 = px.pie(df, names="region", values="revenue")
st.plotly_chart(fig2, width="stretch")

# ================= PREDICTION =================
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

# Add encoded columns correctly
for col in features:
    if col.startswith("product_"):
        input_data[col] = 1 if col == f"product_{product}" else 0
    elif col.startswith("region_"):
        input_data[col] = 1 if col == f"region_{region}" else 0
    else:
        if col not in input_data.columns:
            input_data[col] = 0

# Ensure correct column order
input_data = input_data[features]

# Prediction
if st.button("Predict Revenue"):
    pred = model.predict(input_data)[0]
    st.success(f"💰 Predicted Revenue: ₹{pred:,.0f}")

# ================= FEATURE IMPORTANCE =================
fi_path = os.path.join(BASE_DIR, "../analysis/feature_importance.csv")

if os.path.exists(fi_path):
    fi = pd.read_csv(fi_path)

    st.subheader("🔍 Feature Importance")
    fig3 = px.bar(fi.head(10), x="Importance", y="Feature", orientation="h")
    st.plotly_chart(fig3, width="stretch")
else:
    st.info("Feature importance not available. Run updated model file.")