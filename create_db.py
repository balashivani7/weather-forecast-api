import pandas as pd
import sqlite3
import os

# Make sure the database folder exists
os.makedirs("database", exist_ok=True)

print("Loading CSV...")

# Load the CSV (updated filename)
df = pd.read_csv("test_set.csv")   # <-- UPDATED LINE

# Clean column names
df.columns = df.columns.str.strip()

# Convert datetime column
df["datetime_utc"] = pd.to_datetime(df["datetime_utc"], format="%Y%m%d-%H:%M", errors="coerce")
df = df.dropna(subset=["datetime_utc"])

# Extract year, month, day
df["Year"] = df["datetime_utc"].dt.year
df["Month"] = df["datetime_utc"].dt.month
df["Day"] = df["datetime_utc"].dt.day

# Rename useful columns
df = df.rename(columns={
    "datetime_utc": "Date",
    "_conds": "Weather_Condition",
    "_tempm": "Temperature",
    "_hum": "Humidity",
    "_pressurem": "Pressure",
    "_heatindexm": "Heat_Index"
})

# Replace invalid pressure values (-9999)
df["Pressure"] = df["Pressure"].replace(-9999, None)

# Fill missing values
df = df.fillna(method="ffill")

print("Rows loaded:", len(df))

# Save to SQLite database
conn = sqlite3.connect("database/weather.db")
df.to_sql("weather", conn, if_exists="replace", index=False)
conn.close()

print("weather.db generated successfully!")
