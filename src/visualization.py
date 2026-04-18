import matplotlib.pyplot as plt
import seaborn as sns
import os

def plot_temperature_with_anomalies(df):
    os.makedirs("outputs/graphs", exist_ok=True)

    plt.figure(figsize=(14,6))

    # Normal data
    plt.plot(df["Date"], df["Temperature"], label="Temperature", alpha=0.6)

    # Highlight anomalies
    anomalies = df[df["Anomaly_IQR"] == True]
    plt.scatter(anomalies["Date"], anomalies["Temperature"], color='red', label="Anomalies")

    plt.title("Temperature with Anomalies")
    plt.xlabel("Date")
    plt.ylabel("Temperature")
    plt.legend()

    plt.savefig("outputs/graphs/anomalies_plot.png")
    plt.show()

# Moved this completely outside the first function
def plot_forecast(df, forecast_df):
    # Indented the body of the function correctly
    import matplotlib.pyplot as plt
    import os

    os.makedirs("outputs/graphs", exist_ok=True)

    plt.figure(figsize=(14,6))

    # Historical
    plt.plot(df["Date"], df["Temperature"], label="Historical")

    # Forecast
    plt.plot(
        forecast_df["Date"],
        forecast_df["Predicted_Temperature"],
        color="green",
        linestyle="--",
        label="Forecast"
    )

    plt.title("Temperature Forecast")
    plt.xlabel("Date")
    plt.ylabel("Temperature")
    plt.legend()

    plt.savefig("outputs/graphs/forecast.png")
    plt.show()

def plot_prophet_forecast(model, forecast):
    import os
    os.makedirs("outputs/graphs", exist_ok=True)

    fig = model.plot(forecast)

    # Save figure
    fig.savefig("outputs/graphs/prophet_forecast.png")

    return fig    