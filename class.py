#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Dec  4 11:00:24 2026
README: Class example
@author: karelgreen
"""

#%% Modules
import os
import numpy as np
import pandas as pd
from config import FILE_PATH

#%% Data

os.chdir(FILE_PATH)
data = pd.read_csv("data/pokemon.csv")
df = data[[
    'national_number',
    'english_name',
    'primary_type',
    'secondary_type',
    'color',
    'shape',
    'habitat',
    'percent_male',
    'percent_female',
    'height_m',
    'weight_kg',
    'egg_group_1',
    'egg_group_2',
    'hp', 
    'attack', 
    'defense',
    'sp_attack', 
    'sp_defense', 
    'speed', 
    'base_total',
    'abilities_0', 
    'abilities_1',
    'abilities_2', 
    'abilities_hidden'
    ]]

#%%Defining class

class Pokemon:
    def __init__(self, **kwargs):
        for key, value in kwargs.items():
            setattr(self, key, value)
            

for row in df.to_dict('records'): #converts each row in my df to a dictionary
    name = row['english_name'].capitalize() #capitalises the first letter of the name
    globals()[name] = Pokemon(**row) #makes the pokemon object for each pokemon