import pandas as pd
import numpy as np

def generate_climate_data(start_date="2000-01-01", end_date="2023-12-31"):
    """
    Generate synthetic climate dataset with:
    - Trend (global warming)
    - Seasonality
    - Noise
    - Anomalies
    """

    dates = pd.date_range(start=start_date, end=end_date, freq='D')
    n = len(dates)

    # 🔥 Base temperature trend (global warming simulation)
    trend = np.linspace(15, 17, n)  # gradual increase

    # 🌦️ Seasonal pattern (sin wave)
    seasonal = 10 * np.sin(2 * np.pi * np.arange(n) / 365)

    # 🎲 Random noise
    noise = np.random.normal(0, 1.5, n)

    # 🌡️ Final temperature
    temperature = trend + seasonal + noise

    # 🌧️ Rainfall simulation
    rainfall = np.random.gamma(shape=2, scale=2, size=n)

    # 💨 CO2 increasing trend
    co2 = np.linspace(370, 420, n) + np.random.normal(0, 2, n)

    # ⚠️ Inject anomalies
    anomaly_indices = np.random.choice(n, size=int(0.03 * n), replace=False)
    temperature[anomaly_indices] += np.random.choice([15, -15], size=len(anomaly_indices))

    df = pd.DataFrame({
        "Date": dates,
        "Temperature": temperature,
        "Rainfall": rainfall,
        "CO2": co2
    })

    return df