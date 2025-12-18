import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# -----------------------------
# Configuration
# -----------------------------
START_TIME = datetime.now() - timedelta(hours=5)
INTERVAL_MINUTES = 5
TOTAL_POINTS = 60  # 5 hours of data
BASE_CPU = 50

# -----------------------------
# Generate timestamps
# -----------------------------
timestamps = [
    START_TIME + timedelta(minutes=i * INTERVAL_MINUTES)
    for i in range(TOTAL_POINTS)
]

# -----------------------------
# Generate realistic CPU values
# -----------------------------
np.random.seed(42)

trend = np.linspace(0, 20, TOTAL_POINTS)           # gradual increase
noise = np.random.normal(0, 3, TOTAL_POINTS)       # small randomness
cpu_values = BASE_CPU + trend + noise

# Clip values between 0–100
cpu_values = np.clip(cpu_values, 0, 100)

# -----------------------------
# Create DataFrame
# -----------------------------
df = pd.DataFrame({
    "timestamp": timestamps,
    "value": cpu_values.round(2)
})

# -----------------------------
# Save to CSV
# -----------------------------
df.to_csv("data/historical_metrics.csv", index=False)

print("✅ Historical CPU metric data generated successfully.")
print(df.head())
