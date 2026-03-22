import pandas as pd
import joblib
import os

from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression

BASE_DIR = os.path.dirname(__file__)

df = pd.read_csv(os.path.join(BASE_DIR, "../data/sales_data.csv"))

# Encode
categorical_cols = df.select_dtypes(include=['object']).columns
df = pd.get_dummies(df, columns=categorical_cols, drop_first=True)

X = df.drop("revenue", axis=1)
y = df["revenue"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

models = {
    "Linear Regression": LinearRegression(),
    "Random Forest": RandomForestRegressor(n_estimators=120)
}

best_model = None
best_score = -1

for name, model in models.items():
    model.fit(X_train, y_train)
    preds = model.predict(X_test)
    score = r2_score(y_test, preds)
    print(f"{name} R2 Score: {score:.3f}")

    if score > best_score:
        best_score = score
        best_model = model

print("✅ Best Model Selected")

# Save
joblib.dump(best_model, os.path.join(BASE_DIR, "model.pkl"))
joblib.dump(list(X.columns), os.path.join(BASE_DIR, "features.pkl"))

# Feature importance (if RF)
if hasattr(best_model, "feature_importances_"):
    importance = pd.DataFrame({
        "Feature": X.columns,
        "Importance": best_model.feature_importances_
    }).sort_values(by="Importance", ascending=False)

    importance.to_csv(os.path.join(BASE_DIR, "feature_importance.csv"), index=False)

print("✅ Model + features saved")