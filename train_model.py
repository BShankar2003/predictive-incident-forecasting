import pandas as pd
import pickle
from statsmodels.tsa.arima.model import ARIMA
import os

# -----------------------------
# Load historical data
# -----------------------------
print("📥 Loading historical metrics...")
df = pd.read_csv("data/historical_metrics.csv")

# Ensure proper datetime handling
df["timestamp"] = pd.to_datetime(df["timestamp"])
df.set_index("timestamp", inplace=True)

series = df["value"]

# -----------------------------
# Train ARIMA model
# -----------------------------
print("🧠 Training ARIMA model...")
model = ARIMA(series, order=(1, 1, 1))
trained_model = model.fit()

# -----------------------------
# Save model
# -----------------------------
os.makedirs("model", exist_ok=True)

with open("model/arima_model.pkl", "wb") as f:
    pickle.dump(trained_model, f)

print("✅ ARIMA model trained and saved successfully.")
