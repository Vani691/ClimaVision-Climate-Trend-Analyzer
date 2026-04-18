from src.preprocessing import preprocess_pipeline
from src.feature_engineering import feature_engineering_pipeline
from src.anomaly_detection import anomaly_pipeline
from src.visualization import plot_temperature_with_anomalies

from src.prophet_forecasting import prepare_prophet_data, train_prophet, make_forecast
from src.visualization import plot_prophet_forecast


INPUT_PATH = "data/raw/climate_data.csv"
OUTPUT_PATH = "data/processed/cleaned_climate_data.csv"

# Step 1: Preprocess
df = preprocess_pipeline(INPUT_PATH, OUTPUT_PATH)

# Step 2: Feature Engineering
df = feature_engineering_pipeline(df)

# Step 3: Anomaly Detection
df = anomaly_pipeline(df)

print("IQR Anomalies:", df["Anomaly_IQR"].sum())
print("Z-score Anomalies:", df["Anomaly_Z"].sum())

print(df.head())
print("\nAnomalies Detected:")
print(df[["Temperature", "Anomaly_IQR", "Anomaly_Z"]].head())

# Step 4: Visualization
plot_temperature_with_anomalies(df)

# Step 5: Forecasting with Prophet
prophet_df = prepare_prophet_data(df)

model = train_prophet(prophet_df)

forecast = make_forecast(model)

plot_prophet_forecast(model, forecast)
print("✅ Prophet forecasting completed")

# Save final enriched dataset
df.to_csv("data/processed/final_climate_data.csv", index=False)
print("✅ Final dataset with features saved")

