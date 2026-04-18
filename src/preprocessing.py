import pandas as pd
import numpy as np
import os

def load_data(file_path):
    """Load dataset"""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"{file_path} not found")

    df = pd.read_csv(file_path)
    return df


def convert_date(df):
    """Convert Date column to datetime"""
    df["Date"] = pd.to_datetime(df["Date"], errors='coerce')
    return df


def handle_missing_values(df):
    """Handle missing values intelligently"""
    # Check missing
    missing = df.isnull().sum()

    print("\n🔍 Missing Values:\n", missing)

    # Drop rows where Date is missing
    df = df.dropna(subset=["Date"])

    # Fill numeric columns with interpolation
    numeric_cols = ["Temperature", "Rainfall", "CO2"]
    df[numeric_cols] = df[numeric_cols].interpolate(method='linear')

    return df


def remove_duplicates(df):
    """Remove duplicate rows"""
    before = len(df)
    df = df.drop_duplicates()
    after = len(df)

    print(f"Removed {before - after} duplicate rows")
    return df


def sort_data(df):
    """Sort data by date"""
    df = df.sort_values(by="Date")
    return df


def save_processed_data(df, output_path):
    """Save cleaned dataset"""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    print(f"✅ Processed data saved at {output_path}")


def preprocess_pipeline(input_path, output_path):
    """Full preprocessing pipeline"""
    df = load_data(input_path)
    df = convert_date(df)
    df = handle_missing_values(df)
    df = remove_duplicates(df)
    df = sort_data(df)

    save_processed_data(df, output_path)

    return df