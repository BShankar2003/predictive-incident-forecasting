import pickle
import pandas as pd
from datetime import timedelta

# -----------------------------
# Configuration
# -----------------------------
FORECAST_STEPS = 10
CPU_THRESHOLD = 85

# -----------------------------
# Load historical data
# -----------------------------
df = pd.read_csv("data/historical_metrics.csv")
df["timestamp"] = pd.to_datetime(df["timestamp"])
df.set_index("timestamp", inplace=True)

last_timestamp = df.index[-1]

# -----------------------------
# Load trained ARIMA model
# -----------------------------
with open("model/arima_model.pkl", "rb") as f:
    model = pickle.load(f)

# -----------------------------
# Forecast future CPU usage
# -----------------------------
forecast = model.forecast(steps=FORECAST_STEPS)

# -----------------------------
# Generate timestamps
# -----------------------------
future_times = [
    last_timestamp + timedelta(minutes=5 * (i + 1))
    for i in range(FORECAST_STEPS)
]

# -----------------------------
# Incident detection
# -----------------------------
incident_detected = False

for time, value in zip(future_times, forecast):
    value = round(float(value), 2)

    if value >= CPU_THRESHOLD:
        if not incident_detected:
            print(
                f"[{time}] Predicted CPU: {value}% → ⚠️ INCIDENT LIKELY IN {FORECAST_STEPS * 5} MINUTES"
            )
            incident_detected = True
        else:
            print(
                f"[{time}] Predicted CPU: {value}% → 🚨 INCIDENT CONFIRMED"
            )
    else:
        print(f"[{time}] Predicted CPU: {value}%")
