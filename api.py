from fastapi import FastAPI
import pickle
import pandas as pd
from datetime import timedelta

app = FastAPI(title="Predictive Incident Forecasting API")

# -----------------------------
# Configuration
# -----------------------------
FORECAST_STEPS = 10
CPU_THRESHOLD = 85

# -----------------------------
# Load model and data
# -----------------------------
with open("model/arima_model.pkl", "rb") as f:
    model = pickle.load(f)

df = pd.read_csv("data/historical_metrics.csv")
df["timestamp"] = pd.to_datetime(df["timestamp"])
df.set_index("timestamp", inplace=True)

last_timestamp = df.index[-1]

# -----------------------------
# API Endpoint
# -----------------------------
@app.get("/forecast")
def forecast_incident():
    forecast = model.forecast(steps=FORECAST_STEPS)

    future_times = [
        last_timestamp + timedelta(minutes=5 * (i + 1))
        for i in range(FORECAST_STEPS)
    ]

    incident_predicted = False
    breach_time = None

    for time, value in zip(future_times, forecast):
        if float(value) >= CPU_THRESHOLD:
            incident_predicted = True
            breach_time = time
            break

    return {
        "metric": "cpu",
        "forecast_horizon": FORECAST_STEPS,
        "threshold": CPU_THRESHOLD,
        "incident_predicted": incident_predicted,
        "breach_time": breach_time
    }
