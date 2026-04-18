import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
import pandas as pd
import plotly.express as px

from src.feature_engineering import feature_engineering_pipeline
from src.anomaly_detection import anomaly_pipeline
from src.prophet_forecasting import prepare_prophet_data, train_prophet, make_forecast

# ------------------ CONFIG ------------------
st.set_page_config(page_title="ClimaVision 🌍", layout="wide")

st.title("🌍 ClimaVision: Climate Trend Analyzer")
st.markdown("### AI-Powered Climate Intelligence Dashboard")

# ------------------ SIDEBAR ------------------
st.sidebar.header("⚙️ Controls")

uploaded_file = st.sidebar.file_uploader("Upload your dataset (CSV)", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    st.sidebar.success("Custom dataset loaded!")
else:
    df = pd.read_csv("data/raw/climate_data.csv")

# ------------------ SMART COLUMN DETECTION ------------------
df.columns = [col.lower() for col in df.columns]

date_col = None
for col in df.columns:
    if "date" in col or "time" in col or "dt" in col:
        date_col = col
        break

temp_col = None
for col in df.columns:
    if "temp" in col:
        temp_col = col
        break

if date_col is None or temp_col is None:
    st.error("❌ Could not detect Date/Temperature columns")
    st.write(df.columns)
    st.stop()

df = df.rename(columns={
    date_col: "Date",
    temp_col: "Temperature"
})

df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
df = df.dropna(subset=["Date", "Temperature"])

# ------------------ PIPELINE ------------------
df = feature_engineering_pipeline(df)
df = anomaly_pipeline(df)

# ------------------ YEAR FILTER ------------------
years = df["Year"].sort_values().unique()  # ← this line was missing

start_year, end_year = st.sidebar.slider(
    "Select Year Range",
    int(min(years)),
    int(max(years)),
    (int(years[-10]), int(years[-1]))
)
filtered_df = df[(df["Year"] >= start_year) & (df["Year"] <= end_year)]

# ------------------ KPIs ------------------
col1, col2, col3 = st.columns(3)

col1.metric("🌡 Avg Temp", f"{filtered_df['Temperature'].mean():.2f} °C")
col2.metric("⚠️ Total Anomalies", int(filtered_df["Final_Anomaly"].sum()))
col3.metric("💨 Avg CO₂", f"{filtered_df['CO2'].mean():.2f}" if "CO2" in filtered_df.columns else "N/A")

# ------------------ TABS ------------------
tab1, tab2, tab3 = st.tabs(["📊 Trends", "⚠️ Anomalies", "🔮 Forecast"])

# ------------------ TAB 1 ------------------
with tab1:
    fig = px.line(filtered_df, x="Date", y="Temperature")
    fig.update_traces(line=dict(color='cyan', width=2))
    st.plotly_chart(fig, use_container_width=True)

# ------------------ TAB 2 ------------------
with tab2:
    anomalies = filtered_df[filtered_df["Final_Anomaly"] == True]

    fig2 = px.line(filtered_df, x="Date", y="Temperature")
    fig2.update_traces(line=dict(color='lightblue', width=1))

    fig2.add_scatter(
        x=anomalies["Date"],
        y=anomalies["Temperature"],
        mode="markers",
        marker=dict(
            color="red",
            size=9,
            opacity=1,
            line=dict(width=1, color='white')
        ),
        name="Anomalies"
    )

    st.plotly_chart(fig2, use_container_width=True)
    st.warning(f"Total anomalies detected: {len(anomalies)}")

# ------------------ TAB 3 ------------------
with tab3:
    prophet_df = prepare_prophet_data(df)

    model = train_prophet(prophet_df)
    forecast = make_forecast(model)

    fig3 = model.plot(forecast)
    st.pyplot(fig3)