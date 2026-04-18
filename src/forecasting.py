import numpy as np
from sklearn.linear_model import LinearRegression
import pandas as pd


def prepare_data(df):
    df = df.dropna(subset=["Temperature"])
    df = df.reset_index(drop=True)

    df["Time_Index"] = np.arange(len(df))

    # 🔥 Add seasonality (VERY IMPORTANT)
    df["Month"] = df["Date"].dt.month

    return df


def train_model(df):
    X = df[["Time_Index", "Month"]]   # 🔥 added Month
    y = df["Temperature"]

    model = LinearRegression()
    model.fit(X, y)

    return model


def forecast_future(df, model, steps=365):
    last_index = df["Time_Index"].iloc[-1]

    future_index = np.arange(last_index + 1, last_index + steps + 1)

    future_dates = pd.date_range(
        start=df["Date"].iloc[-1],
        periods=steps + 1,
        freq="D"
    )[1:]

    future_months = future_dates.month

    X_future = np.column_stack((future_index, future_months))

    predictions = model.predict(X_future)

    forecast_df = pd.DataFrame({
        "Date": future_dates,
        "Predicted_Temperature": predictions
    })

    return forecast_df