#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Dec 11 12:15:18 2026
README: Downloads the seasonal data using an API
@author: karelgreen
"""

#%%Modules
import requests
import pandas as pd
from config import FILE_PATH

#%%Functions

def check_response(val):
    resp = val.status_code
    
    if resp == 200:
        return("Successful Request")
    else:
        return(f"Failed to retrieve data. Status code: {resp}")

#%% Geating API data
url = "https://archive-api.open-meteo.com/v1/archive?latitude=51.5085&longitude=-0.1257&start_date=2025-01-01&end_date=2026-12-09&daily=temperature_2m_mean,daylight_duration,snowfall_sum,precipitation_sum&timezone=Europe%2FLondon"
response = requests.get(url)
check_response(response)

data = response.json()

#%% Converting to a data frame
df = pd.DataFrame(data["daily"])

df["time"] = pd.to_datetime(df["time"]) #converting date column from string to date time object

#%%Cleaning daily data

daily_data = df.rename(columns={
    "time": "Date",
    "temperature_2m_mean": "Average Temperature (°C)",
    "daylight_duration": "Daylight (hours)",
    "snowfall_sum": "Total Snowfall (cm)",
    "precipitation_sum": "Total Precipitation (mm)"
})

daily_data["Daylight (hours)"] = daily_data["Daylight (hours)"]/3600

#%%Grouping values by month and taking average

month_data = df.groupby(df["time"].dt.to_period("M")).agg({
    "temperature_2m_mean": "mean",
    "daylight_duration": "mean",
    "snowfall_sum": "sum",
    "precipitation_sum": "sum"}).reset_index()

month_data = month_data.rename(columns={
    "time": "Date",
    "temperature_2m_mean": "Average Temperature (°C)",
    "daylight_duration": "Average Daylight (hours)",
    "snowfall_sum": "Total Snowfall (cm)",
    "precipitation_sum": "Total Precipitation (mm)"
})

month_data["Average Daylight (hours)"] = month_data["Average Daylight (hours)"]/3600

#%%Saving dataframes

daily_data.to_csv(FILE_PATH+"/data/daily_weather.csv", index=False)
month_data.to_csv(FILE_PATH+"/data/monthly_weather.csv", index = False)
