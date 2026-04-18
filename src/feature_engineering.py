import pandas as pd


def add_time_features(df):
    """Extract time-based features"""
    df["Year"] = df["Date"].dt.year
    df["Month"] = df["Date"].dt.month
    df["Day"] = df["Date"].dt.day

    return df


def add_season(df):
    """Add season feature"""
    def get_season(month):
        if month in [12, 1, 2]:
            return "Winter"
        elif month in [3, 4, 5]:
            return "Spring"
        elif month in [6, 7, 8]:
            return "Summer"
        else:
            return "Autumn"

    df["Season"] = df["Month"].apply(get_season)
    return df


def add_rolling_features(df):
    """Add rolling averages"""
    df["Temp_Rolling_7"] = df["Temperature"].rolling(window=7).mean()
    df["Temp_Rolling_30"] = df["Temperature"].rolling(window=30).mean()

    return df


def add_lag_features(df):
    """Add lag features"""
    df["Temp_Lag_1"] = df["Temperature"].shift(1)
    df["Temp_Lag_7"] = df["Temperature"].shift(7)

    return df


def feature_engineering_pipeline(df):
    """Complete feature engineering"""
    df = add_time_features(df)
    df = add_season(df)
    df = add_rolling_features(df)
    df = add_lag_features(df)

    return df