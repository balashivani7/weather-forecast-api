from fastapi import FastAPI
from modules.queries import (
    get_weather_by_date,
    get_weather_by_month,
    get_temperature_stats
)

app = FastAPI(title="Delhi Weather API",
              description="20-year weather analytics API",
              version="1.0")


@app.get("/")
def home():
    return {"message": "Delhi Weather API is running!"}


# 1️⃣ Get weather by date
@app.get("/weather/date")
def weather_date(date: str):
    result = get_weather_by_date(date)
    return result.to_dict(orient="records")


# 2️⃣ Get weather by month
@app.get("/weather/month")
def weather_month(month: int, year: int):
    result = get_weather_by_month(month, year)
    return result.to_dict(orient="records")


# 3️⃣ Temperature stats (min, median, max)
@app.get("/temperature-stats")
def temp_stats(year: int):
    result = get_temperature_stats(year)
    return result.to_dict(orient="records")
