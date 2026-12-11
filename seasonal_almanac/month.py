#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Dec  4 14:54:58 2026

@author: karelgreen
"""

#%% Modules
import random
import numpy as np
random.seed(69420)

#%% Data

#%%Classes

class StarSign:
    def __init__(self, name, element, dates, planet):
        
        self.name = name
        self.element = element
        self.dates = dates
        self.planet = planet
        
    def display_info(self):

        print(f"Star Sign: {self.name}")
        print(f"Element: {self.element}")
        print(f"Dates: {self.dates}")
        print(f"Ruling Planet: {self.planet}")
        
    def get_months(self):
        months = self.dates.replace("–", "-").split("-")

        return [
            date.strip().split()[-1]
            for date in months
        ]
        
        

class Month:
    def __init__(self, name, season, season_type,\
                 temperature, rainfall, tarot):

        self.name = name
        self.season = season
        self.season_type = season_type
        self.temperature = temperature
        self.rainfall = rainfall
        self.tarot = tarot
        
    def display_info(self):

        print(f"Month: {self.name}")
        print(f"Season: {self.season}")
        print(f"Season Type: {self.season_type}")
        print(f"Avg. Temperature: {self.temperature}°C")
        print(f"Avg. Rainfall: {self.rainfall}mm")
        print(f"Tarot Card: {self.tarot}")
        print(f"Star Signs: {', '.join(self.star_sign())}")
        print(f"Elements: {', '.join(self.elements())}")

    def star_sign(self):
        return[sign.name for sign in all_star_signs
               if self.name in sign.get_months()]
        
    def elements(self):
        return [sign.element for sign in all_star_signs
            if self.name in sign.get_months()]

#%% Create Star Sign Instances

aries = StarSign("Aries", "Fire", "21 March - 19 April", "Mars")
taurus = StarSign("Taurus", "Earth", "20 April - 20 May", "Venus")
gemini = StarSign("Gemini", "Air", "21 May - 20 June", "Mercury")
cancer = StarSign("Cancer", "Water", "21 June - 22 July", "Moon")
leo = StarSign("Leo", "Fire", "23 July - 22 August", "Sun")
virgo = StarSign("Virgo", "Earth", "23 August - 22 September", "Mercury")
libra = StarSign("Libra", "Air", "23 September - 22 October", "Venus")
scorpio = StarSign("Scorpio", "Water", "23 October - 21 November", "Pluto")
sagittarius = StarSign("Sagittarius", "Fire", "22 November - 21 December", "Jupiter")
capricorn = StarSign("Capricorn", "Earth", "22 December - 19 January", "Saturn")
aquarius = StarSign("Aquarius", "Air", "20 January - 18 February", "Uranus")
pisces = StarSign("Pisces", "Water", "19 February - 20 March", "Neptune")

all_star_signs = [aries, taurus, gemini, cancer, leo, virgo, libra, scorpio,
                  sagittarius, capricorn, aquarius, pisces]
#%% Create Month Instances

jan = Month("January", "Winter", "High Winter", random.randint(0,10), random.randint(0,100), "The Hermit")
feb = Month("February", "Winter", "Late Winter", random.randint(5,15), random.randint(0,100), "The Star")
mar = Month("March", "Spring", "Early Spring", random.randint(5,15), random.randint(0,100), "The Empress")
apr = Month("April", "Spring", "Mid Spring", random.randint(15,20), random.randint(0,100), "The Emperor")
may = Month("May", "Spring", "Late Spring", random.randint(15,20), random.randint(0,100), "The Hierophant")
jun = Month("June", "Summer", "Early Summer", random.randint(20,25), random.randint(0,100), "The Lovers")
jul = Month("July", "Summer", "High Summer", random.randint(25,30), random.randint(0,100), "The Chariot")
aug = Month("August", "Summer", "Late Summer", random.randint(30,35), random.randint(0,100), "Strength")
sep = Month("September", "Autumn", "Early Autumn", random.randint(25,30), random.randint(0,100), "The Hermit")
octo = Month("October", "Autumn", "Mid Autumn", random.randint(15,20), random.randint(0,100), "Wheel of Fortune")
nov = Month("November", "Autumn", "Late Autumn", random.randint(5,15), random.randint(0,100), "Death")
dec = Month("December", "Winter", "Early Winter", random.randint(0,10), random.randint(0,100), "Temperance")

jan.display_info()
print("\n")
jan.star_sign()
print("\n")
jan.elements()

