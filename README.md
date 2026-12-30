# Wisconsin Weather Explorer

A Python data analysis project exploring historical weather patterns in Black River Falls, Wisconsin, using publicly available NOAA weather data.

## Project Overview

This project analyzes daily weather observations from 2025 to identify seasonal temperature patterns, monthly averages, and temperature extremes.

The goal is to practice working with real-world datasets, performing exploratory data analysis, creating visualizations, and communicating findings through a written report.

## Technologies Used

- Python 3
- Pandas
- Matplotlib
- NOAA Global Historical Climatology Network – Daily (GHCN-Daily)
- Git and GitHub

## Key Findings

Analysis of 365 daily records from 2025 revealed:

- Average daily high temperature: 57.5°F
- Average daily low temperature: 33.2°F
- Highest recorded temperature: 95°F
- Lowest recorded temperature: -28°F
- Warmest month by average high: July (84.8°F)
- Coldest month by average high: January (25.3°F)

## Visualizations

### Monthly Average Temperatures

This chart compares average daily high and low temperatures throughout the year.

![Monthly Temperature Chart](charts/monthly_temperature.png)

### Monthly Temperature Extremes

This chart highlights the highest and lowest recorded temperatures for each month.

![Temperature Extremes Chart](charts/temperature_extremes.png)

## Project Structure

```text
wisconsin-weather-explorer/
├── charts/
├── data/
├── reports/
├── analyze_weather.py
├── download_weather.py
├── generate_report.py
├── inspect_weather.py
├── temperature_extremes.py
├── visualize_weather.py
└── README.md
```

## Data Limitations

Precipitation and snowfall measurements were unavailable for the selected station during the 2025 reporting period. These variables were excluded rather than treating missing measurements as zero.

This project focuses on temperature analysis.

## Running the Project

1. Clone this repository.
2. Install the required libraries:

   `python -m pip install pandas matplotlib`

3. Run the data download script:

   `python download_weather.py`

4. Inspect the dataset:

   `python inspect_weather.py`

5. Generate the monthly summary:

   `python analyze_weather.py`

6. Generate the visualizations:

   `python visualize_weather.py`

   `python temperature_extremes.py`

7. Generate the written report:

   `python generate_report.py`

## Data Source

NOAA National Centers for Environmental Information (NCEI)

[Global Historical Climatology Network – Daily](https://www.ncei.noaa.gov/products/land-based-station/global-historical-climatology-network-daily)

## Author

Rachael Shoemaker

Developed as a personal Python and data analysis portfolio project.