#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Dec 17 12:38:20 2026
README: Requesting book data based on goodreads ISBN information
@author: karelgreen
"""
#%%Modules
import requests
import pandas as pd
from config import FILE_PATH
import numpy as np

#%% Data
df = pd.read_csv(FILE_PATH+'/data/goodreads_library_export.csv')

read = df[df["Exclusive Shelf"]=="read"] #Only selecting books I've read
read["Date Read"] = pd.to_datetime(read["Date Read"]) #Converting date read into a datetime object

recent = read[read["Date Read"].dt.year.isin([2025, 2026])]#Only getting books from the last two years

#%% Cleaning up book titles
recent["Book Title"] = recent["Title"].str.split(" (", regex=False).str[0]

#%% Getting data from the API via the ISBN

# isbn = np.array(recent["ISBN13"].str.strip('="'))[4]
# url = f"https://openlibrary.org/isbn/{isbn}.json"
# response = requests.get(url)
# data = response.json()
# data.keys()
# data.get('title')

# author_key = data.get("authors")[0].get("key")


# author_url = f"https://openlibrary.org{author_key}.json"
# author_response = requests.get(author_url)
# author_data = author_response.json()

"""
I don't always have the ISBN but I do have the name and title so trying that instead.

Will try and match to format after getting the book information
"""


#%% Getting data from the API via non ISBN means

title = recent["Title"].iloc[4]
author = recent["Author"].iloc[4]
org_pub = recent["Original Publication Year"].iloc[4]
pub = recent["Year Published"].iloc[4]

url = "https://openlibrary.org/search.json"
response = requests.get(url, params={"q":f'author:"{author}" AND publish_year:{pub}'})
assert response.status_code == 200
data = response.json()
search = pd.DataFrame(data["docs"])
search = search[search["language"].isin([["eng"]])]

# results = search[[
#     "title",
#     "author_name",
#     "first_publish_year",
#     "edition_count",
#     "key",
#     "language"
# ]]