from prophet import Prophet
import pandas as pd


def prepare_prophet_data(df):
    prophet_df = df[["Date", "Temperature"]].rename(
        columns={"Date": "ds", "Temperature": "y"}
    )
    return prophet_df


def train_prophet(df):
    model = Prophet()
    model.fit(df)
    return model


def make_forecast(model, periods=365):
    future = model.make_future_dataframe(periods=periods)
    forecast = model.predict(future)
    return forecast