
import pandas as pd
from pathlib import Path

# Black River Falls Airport
STATION_ID = "USR0000WBRF"

# NOAA data request
DATA_URL = (
    "https://www.ncei.noaa.gov/access/services/data/v1?"
    f"dataset=daily-summaries"
    f"&stations={STATION_ID}"
    "&startDate=2025-01-01"
    "&endDate=2025-12-31"
    "&dataTypes=TMAX,TMIN,PRCP,SNOW"
    "&units=standard"
    "&format=csv"
)

# Create data folder
DATA_FOLDER = Path("data")
DATA_FOLDER.mkdir(exist_ok=True)

print("Downloading historical weather data...")

# Download weather observations
weather = pd.read_csv(DATA_URL)

# Save dataset
output_file = DATA_FOLDER / "black_river_falls_weather.csv"
weather.to_csv(output_file, index=False)

print("\nDownload complete!")
print(f"Records downloaded: {len(weather):,}")
print(f"Saved to: {output_file}")

print("\nFirst five records:")
print(weather.head())

print("\nAvailable columns:")
print(weather.columns.tolist())
