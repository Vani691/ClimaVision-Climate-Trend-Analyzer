import numpy as np
import pandas as pd


def detect_anomalies_residual(df):
    """Residual-based anomaly detection (trend deviation)"""

    # Ensure rolling exists
    if "Temp_Rolling_30" not in df.columns:
        window = 12 if len(df) > 365 else 3
        df["Temp_Rolling_30"] = df["Temperature"].rolling(window=window).mean()

    # Residual
    df["Residual"] = df["Temperature"] - df["Temp_Rolling_30"]

    temp_df = df.dropna(subset=["Residual"])

    if len(temp_df) == 0:
        df["Anomaly_Residual"] = False
        return df

    Q1 = temp_df["Residual"].quantile(0.25)
    Q3 = temp_df["Residual"].quantile(0.75)
    IQR = Q3 - Q1

    lower = Q1 - 1.0 * IQR
    upper = Q3 + 1.0 * IQR

    df["Anomaly_Residual"] = (
        (df["Residual"] < lower) |
        (df["Residual"] > upper)
    )

    return df


def detect_anomalies_zscore(df):
    """Z-score anomaly detection (statistical deviation)"""

    std = df["Temperature"].std()

    if std == 0 or np.isnan(std):
        df["Z_score"] = 0
        df["Anomaly_Z"] = False
        return df

    mean = df["Temperature"].mean()

    df["Z_score"] = (df["Temperature"] - mean) / std

    # 🔥 More sensitive threshold for real data
    df["Anomaly_Z"] = df["Z_score"].abs() > 1.5

    return df


def anomaly_pipeline(df):
    df = detect_anomalies_residual(df)
    df = detect_anomalies_zscore(df)

    # 🔥 FINAL COMBINED ANOMALY
    df["Final_Anomaly"] = (
        df["Anomaly_Residual"] |
        df["Anomaly_Z"]
    )

    return df