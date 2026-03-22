# 🚀 AI-Powered Sales Intelligence & Revenue Prediction Dashboard

An end-to-end data science project that analyzes sales data, generates business insights, and predicts revenue using machine learning.

---

## 📊 Project Overview

This project combines:
- Data Analysis
- Machine Learning
- Business Intelligence Dashboard

to help businesses make data-driven decisions.

---

## 🔥 Key Features

- 📈 Sales KPI Tracking (Revenue, Orders)
- 🤖 Machine Learning Revenue Prediction
- 📊 Interactive Dashboard using Streamlit
- 📉 Feature Importance Analysis
- 📦 Real-time user input prediction

---

## 🧠 Machine Learning

- Model: Random Forest Regressor
- Feature Engineering: One-hot encoding
- Evaluation: R² Score
- Prediction: Real-time inference via UI

---

## 📸 Dashboard Screenshots

### 📊 Dashboard Overview
![Dashboard](assets/dashboard.png)

### 📈 Sales Trends
![Trends](assets/trends.png)

### 🔮 Prediction System
![Prediction](assets/prediction.png)

### 🔍 Feature Importance
![Feature](assets/feature.png)

---

## 🛠️ Tech Stack

- Python
- Pandas, NumPy
- Scikit-learn
- Streamlit
- Plotly

---

## ⚙️ How to Run

```bash
git clone https://github.com/priyaba-04/sales-intelligence-dashboard.git
cd sales-intelligence-dashboard

pip install -r requirements.txt
python analysis/generate_data.py
python analysis/model.py
streamlit run dashboard/app.py

Project Structure
sales-dashboard-project/
│
├── analysis/
│   ├── generate_data.py
│   ├── model.py
│
├── dashboard/
│   └── app.py
│
├── data/
│   └── sales_data.csv
│
├── assets/          ← screenshots
├── requirements.txt
└── README.md
💡 Business Insights
Identified key drivers of revenue (price, quantity, product type)
Built predictive system for revenue forecasting
Enabled decision-making through interactive dashboard
🎯 Future Improvements
Deploy on cloud (Streamlit Cloud)
Add time-series forecasting
Integrate real-world dataset
👤 Author

Priya
AI & Data Science Engineer
