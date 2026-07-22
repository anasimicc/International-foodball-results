# %% Import libraries

import pandas as pd

# %% First csv file - results.csv

df_results = pd.read_csv("results.csv")
print("---GAMES RESULTS---")

print("First 5 rows:")
print(df_results.head())
print()

print("Number of unique values per column:")
print(df_results.nunique()) 
print()

# Interesting observation no.1 - we see that we dont have the same number of unique values for home_team and away_team
# Are there some teams that only played at home and never away?

set_home_team = set(df_results["home_team"].unique())
set_away_team = set(df_results["away_team"].unique())

print("Teams that played at home, but didnt play away:")
print(set_home_team - set_away_team)
print()

print("Teams that played away, but didnt play at home:")
print(set_away_team - set_home_team)
print()

# After seeing those results, we want to see exact matches where those teams played, so we can get some more information

print("Matches with teams that played at home, but didnt play away:")
print(df_results[df_results["home_team"].isin(set_home_team - set_away_team)])
print()

# Some interesting facts:
#   1. Niue had two games and didnt score a single goal

print("Matches with teams that played away, but didnt play at home:")
print(df_results[df_results["away_team"].isin(set_away_team - set_home_team)])
print()

# Some interesting facts:
#   1. Only 20% of those games were friendly

# Interesting observation no.2 - we see that there are 269 countries - inspect whether the territories are counted or there were some misspellings

print(df_results["country"].unique())

# We see that there are a lot of territories that are not recognized countries, as well as some countries that dont exist anymore (changed the name, separated etc.)

# %%
