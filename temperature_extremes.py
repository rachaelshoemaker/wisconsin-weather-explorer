
import pandas as pd
import matplotlib.pyplot as plt

# Load the monthly weather summary
weather = pd.read_csv("data/monthly_weather_summary.csv")

# Create the chart
plt.figure(figsize=(12, 6))

plt.plot(
    weather["MONTH_NAME"],
    weather["HIGHEST_TEMP"],
    marker="o",
    label="Highest Temperature"
)

plt.plot(
    weather["MONTH_NAME"],
    weather["LOWEST_TEMP"],
    marker="o",
    label="Lowest Temperature"
)

# Format the chart
plt.title("Monthly Temperature Extremes in Black River Falls, WI (2025)")
plt.xlabel("Month")
plt.ylabel("Temperature (°F)")
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.legend()

plt.tight_layout()

# Save the chart
plt.savefig("charts/temperature_extremes.png", dpi=300)

# Display the chart
plt.show()

print("Temperature extremes chart saved successfully!")
