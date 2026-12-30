
import pandas as pd

# Load downloaded weather data
weather = pd.read_csv("data/black_river_falls_weather.csv")

print("DATASET OVERVIEW")
print("----------------")
print("Total records:", len(weather))
print("Date range:", weather["DATE"].min(), "to", weather["DATE"].max())

print("\nMISSING VALUES")
print("--------------")
print(weather.isna().sum())

print("\nTEMPERATURE SUMMARY")
print("-------------------")
print(weather[["TMAX", "TMIN"]].describe())

print("\nDATA TYPES")
print("----------")
print(weather.dtypes)
