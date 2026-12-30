
import pandas as pd

# Load the original weather data
weather = pd.read_csv("data/black_river_falls_weather.csv")

# Convert DATE into a datetime format
weather["DATE"] = pd.to_datetime(weather["DATE"])

# Extract year and month
weather["YEAR"] = weather["DATE"].dt.year
weather["MONTH"] = weather["DATE"].dt.month
weather["MONTH_NAME"] = weather["DATE"].dt.month_name()

# Calculate average monthly temperatures
monthly_weather = (
    weather.groupby(["MONTH", "MONTH_NAME"])
    .agg(
        AVG_HIGH=("TMAX", "mean"),
        AVG_LOW=("TMIN", "mean"),
        HIGHEST_TEMP=("TMAX", "max"),
        LOWEST_TEMP=("TMIN", "min")
    )
    .reset_index()
)

# Round temperature values
temperature_columns = [
    "AVG_HIGH",
    "AVG_LOW",
    "HIGHEST_TEMP",
    "LOWEST_TEMP"
]

monthly_weather[temperature_columns] = (
    monthly_weather[temperature_columns].round(1)
)

# Display results
print("\nMONTHLY WEATHER SUMMARY")
print("-----------------------")
print(monthly_weather.to_string(index=False))

# Save monthly summary
monthly_weather.to_csv(
    "data/monthly_weather_summary.csv",
    index=False
)

print("\nMonthly summary saved successfully!")
