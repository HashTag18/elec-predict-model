import pandas as pd

# Load your forecast vs actual CSV
df = pd.read_csv("outputs/forecast_vs_actual.csv", parse_dates=["timestamp"])

# Add hour and date for grouping
df["hour"] = df["timestamp"].dt.hour
df["date"] = df["timestamp"].dt.date

# Define threshold: top 10% as peak hours
threshold = df["predicted_usage"].quantile(0.90)

# Label peak hours
df["is_peak_hour"] = df["predicted_usage"] > threshold

# Add a usage level for Power BI coloring
df["usage_level"] = pd.cut(
    df["predicted_usage"],
    bins=[-float("inf"), threshold, float("inf")],
    labels=["Normal", "Peak"]
)

# Save it for Power BI
df.to_csv("outputs/with_peak_hours.csv", index=False)
print("✅ Peak hours labeled and saved to with_peak_hours.csv")
