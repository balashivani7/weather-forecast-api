from .db import run_query

def get_weather_by_date(date):
    query = f"""
        SELECT Date, Weather_Condition, Temperature, Humidity, Pressure
        FROM weather
        WHERE Date = '{date}'
    """
    return run_query(query)

def get_weather_by_month(month, year):
    query = f"""
        SELECT Date, Weather_Condition, Temperature, Humidity, Pressure
        FROM weather
        WHERE Month = {month} AND Year = {year}
    """
    return run_query(query)

def get_temperature_stats(year):
    query = f"""
        SELECT Month,
               MIN(Temperature) AS Min_Temp,
               MAX(Temperature) AS Max_Temp,
               ROUND(AVG(Temperature),2) AS Median_Temp
        FROM weather
        WHERE Year = {year}
        GROUP BY Month
        ORDER BY Month
    """
    return run_query(query)
