import pandas as pd
import joblib
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error

df = pd.read_csv("data/preprocessed_power_data.csv", parse_dates=["Datetime"])
df.rename(columns={"Datetime": "timestamp"}, inplace=True)

# Feature engineering
df["hour"] = df["timestamp"].dt.hour
df["dayofweek"] = df["timestamp"].dt.dayofweek
df["month"] = df["timestamp"].dt.month

# Define features and target
X = df[["hour", "dayofweek", "month", "Global_active_power", "Voltage", 
        "Sub_metering_1", "Sub_metering_2", "Sub_metering_3"]]
y = df["Global_active_power"]

# Drop rows where target or features are NaN
data = pd.concat([X, y], axis=1)
data.dropna(inplace=True)

# Re-split
X = data.drop("Global_active_power", axis=1)
y = data["Global_active_power"]


# Train/test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# Save model
joblib.dump(model, "models/energy_forecast_model.pkl")

# Evaluate
y_pred = model.predict(X_test)
mse = mean_squared_error(y_test, y_pred)
print(f"Test MSE: {mse:.4f}")

# --- ✅ Save Feature Importances ---
importances = model.feature_importances_
importance_df = pd.DataFrame({
    "feature": X.columns,
    "importance": importances
}).sort_values(by="importance", ascending=False)

importance_df.to_csv("outputs/feature_importance.csv", index=False)
print("✅ Saved feature_importance.csv in outputs/")
