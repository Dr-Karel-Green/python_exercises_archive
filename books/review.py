#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Dec 17 11:21:38 2026
README: Makes some plots based on the books i've read on goodreads
@author: karelgreen
"""
#%% Modules
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from config import FILE_PATH

#%% Data
df = pd.read_csv(FILE_PATH+'/data/goodreads_library_export.csv')

read = df[df["Exclusive Shelf"]=="read"] #Only selecting books I've read
read["Date Read"] = pd.to_datetime(read["Date Read"]) #Converting date read into a datetime object

recent = read[read["Date Read"].dt.year.isin([2025, 2026])]#Only getting books from the last two years



#%% Format
recent["Format"] = recent["Binding"].replace({
    "Kindle Edition": "Ebook",
    "ebook": "Ebook",
    "Audible Audio": "Audiobook",
    "Hardcover": "Hardback"
})

format_dict = {"Hardback":1, "Paperback":2, "Ebook":3, "Audiobook":4}

recent["Format_num"] = recent["Format"].map(format_dict)

#%% Pages by format

pages_by_format = recent.groupby("Format")["Number of Pages"].sum()

#%%Basic summary
bns = np.arange(1965, 2035, 5)

fig, ax = plt.subplots(2,2, figsize=[6.4*2.5, 4.8*2])

ax[0,0].hist(recent["Original Publication Year"].dropna(), bins=bns,
 color="limegreen", edgecolor="white", histtype="bar")
ax[0,0].set_xlabel("Publication Year")
ax[0,0].set_ylabel("# of books")

ax[0,1].pie(recent["Format_num"].value_counts(), labels=recent["Format"].value_counts().index,
                                                       autopct="%1.0f%%")

ax[1,0].bar(pages_by_format.index, pages_by_format.values)

plt.tight_layout()