import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

# --- Load Data ---
@st.cache_data
def load_data():
    df = pd.read_csv("outputs/forecast_vs_actual.csv", parse_dates=["timestamp"])
    df.rename(columns={
        "timestamp": "Datetime",
        "actual_usage": "Global_active_power",
        "predicted_usage": "Forecast"
    }, inplace=True)
    df["Date"] = df["Datetime"].dt.date
    df["Hour"] = df["Datetime"].dt.hour
    return df

df = load_data()

# --- App Layout ---
st.set_page_config(page_title="Smart Energy Forecast Dashboard", layout="wide")
st.title("⚡ Smart Energy Forecasting Dashboard")

# --- Chart Selection ---
chart_option = st.selectbox(
    "📊 Select Visualization",
    ["Forecast vs Actual", "Peak vs Non-Peak Hours", "Daily Usage Trends"]
)

# --- Option 1: Forecast vs Actual ---
if chart_option == "Forecast vs Actual":
    st.subheader("📈 Forecast vs Actual Usage")

    fig1 = px.line(
        df,
        x="Datetime",
        y=["Global_active_power", "Forecast"],
        labels={"value": "Power Usage (kW)", "variable": "Legend"},
        title="Forecasted vs Actual Power Usage Over Time"
    )
    fig1.update_traces(mode="lines")
    st.plotly_chart(fig1, use_container_width=True)

# --- Option 2: Peak vs Non-Peak Hour Analysis ---
elif chart_option == "Peak vs Non-Peak Hours":
    st.subheader("🕒 Dynamic Peak vs Non-Peak Hour Analysis")

    hourly_avg = df.groupby("Hour")["Global_active_power"].mean()
    threshold = hourly_avg.quantile(0.75)
    peak_hours = hourly_avg[hourly_avg >= threshold].index.tolist()

    fig2, ax = plt.subplots(figsize=(8, 2.8))
    colors = ['red' if hour in peak_hours else 'green' for hour in hourly_avg.index]
    ax.bar(hourly_avg.index, hourly_avg.values, color=colors)
    ax.set_xticks(range(24))
    ax.set_xlabel("Hour of Day")
    ax.set_ylabel("Avg Power Usage (kW)")
    ax.set_title("Hourly Usage (Red = Peak Hours)", fontsize=12)
    fig2.tight_layout()

    st.pyplot(fig2, use_container_width=False)

    st.markdown(
        f"""
        - 🔴 **Peak Hours (Top 25%)**: {', '.join(map(str, peak_hours))}  
        - 🟢 Other hours = Non-Peak
        """
    )

# --- Option 3: Daily Usage Trends ---
elif chart_option == "Daily Usage Trends":
    st.subheader("📅 Daily Usage Trend")

    daily_avg = df.groupby("Date")[["Global_active_power", "Forecast"]].mean().reset_index()
    fig3 = px.line(
        daily_avg,
        x="Date",
        y=["Global_active_power", "Forecast"],
        labels={"value": "Avg Usage (kW)", "variable": "Legend"},
        title="Daily Average Usage (Actual vs Forecast)"
    )
    st.plotly_chart(fig3, use_container_width=True)

# --- Optional: Raw Data View ---
with st.expander("🔍 Show Raw Data"):
    st.dataframe(df)
