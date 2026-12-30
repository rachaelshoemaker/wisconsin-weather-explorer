
import pandas as pd
from pathlib import Path

# Load the weather data
weather = pd.read_csv("data/black_river_falls_weather.csv")
monthly = pd.read_csv("data/monthly_weather_summary.csv")

# Calculate annual statistics
average_high = weather["TMAX"].mean()
average_low = weather["TMIN"].mean()

highest_temperature = weather["TMAX"].max()
lowest_temperature = weather["TMIN"].min()

warmest_month = monthly.loc[monthly["AVG_HIGH"].idxmax()]
coldest_month = monthly.loc[monthly["AVG_HIGH"].idxmin()]

highest_month = monthly.loc[monthly["HIGHEST_TEMP"].idxmax()]
lowest_month = monthly.loc[monthly["LOWEST_TEMP"].idxmin()]

# Create the report
report = f"""
WISCONSIN WEATHER EXPLORER
Black River Falls, Wisconsin
Annual Weather Analysis: 2025

----------------------------------------

DATASET OVERVIEW

Total daily records: {len(weather)}
Date range: {weather["DATE"].min()} to {weather["DATE"].max()}

TEMPERATURE SUMMARY

Average daily high: {average_high:.1f}°F
Average daily low: {average_low:.1f}°F

Highest recorded temperature: {highest_temperature}°F
Lowest recorded temperature: {lowest_temperature}°F

MONTHLY FINDINGS

Warmest month by average high:
{warmest_month["MONTH_NAME"]} ({warmest_month["AVG_HIGH"]}°F)

Coldest month by average high:
{coldest_month["MONTH_NAME"]} ({coldest_month["AVG_HIGH"]}°F)

Highest monthly temperature:
{highest_month["MONTH_NAME"]} ({highest_month["HIGHEST_TEMP"]}°F)

Lowest monthly temperature:
{lowest_month["MONTH_NAME"]} ({lowest_month["LOWEST_TEMP"]}°F)

DATA LIMITATIONS

Precipitation and snowfall measurements were unavailable
for this station during the selected reporting period.

These variables were excluded from the analysis rather
than treating missing measurements as zero.

----------------------------------------

Data source:
NOAA Global Historical Climatology Network - Daily (GHCN-Daily)

Analysis created using Python, Pandas, and Matplotlib.
"""

# Create reports folder if needed
Path("reports").mkdir(exist_ok=True)

# Save the report
report_path = Path("reports/weather_analysis_report.txt")
report_path.write_text(report, encoding="utf-8")

print(report)
print("\nReport saved to reports/weather_analysis_report.txt")

