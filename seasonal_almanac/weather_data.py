#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Dec 11 13:11:41 2026
README: Plots the daily temperature and hours of daylight 
@author: karelgreen
"""
#%% Modules
import pandas as pd
from config import FILE_PATH
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

#%%Data
df = pd.read_csv(FILE_PATH+"/data/daily_weather.csv")
month_df = pd.read_csv(FILE_PATH+"/data/monthly_weather.csv")

date = pd.to_datetime(df["Date"])
temp = np.array(df["Average Temperature (°C)"])
daylight = np.array(df["Daylight (hours)"])

month = pd.to_datetime(month_df["Date"])
month_temp = np.array(month_df["Average Temperature (°C)"])

#%%Plotting
plt.figure(figsize=(17, 5))

ax = plt.gca()

plt.plot(date, daylight, linestyle="--", color="lightgrey", label="Daylight (Hours)")
plt.plot(date, temp, color="mediumslateblue", label="Temperature (°C)")
plt.plot(month, month_temp, color="mediumslateblue",
         linewidth=1, marker="o", markersize=6,
         markerfacecolor="mediumslateblue", markeredgecolor="white", label="Month Average Temp (°C)")
plt.xlabel("Date")
plt.ylabel("Temperature (°C) / Daylight (Hours)")

ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %y'))
ax.xaxis.set_major_locator(mdates.MonthLocator())

plt.legend()
plt.tight_layout()
plt.savefig(FILE_PATH+"/temp_daylight.pdf")
plt.show()