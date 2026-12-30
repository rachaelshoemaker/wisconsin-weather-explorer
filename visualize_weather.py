
import pandas as pd
import matplotlib.pyplot as plt

# Load the monthly weather summary
weather = pd.read_csv("data/monthly_weather_summary.csv")

# Create the chart
plt.figure(figsize=(12, 6))

plt.plot(
    weather["MONTH_NAME"],
    weather["AVG_HIGH"],
    marker="o",
    label="Average High"
)

plt.plot(
    weather["MONTH_NAME"],
    weather["AVG_LOW"],
    marker="o",
    label="Average Low"
)

# Add chart labels and formatting
plt.title("Average Monthly Temperatures in Black River Falls, WI (2025)")
plt.xlabel("Month")
plt.ylabel("Temperature (°F)")
plt.xticks(rotation=45)
plt.grid(True, alpha=0.3)
plt.legend()

plt.tight_layout()

# Save the chart
plt.savefig("charts/monthly_temperature.png", dpi=300)

# Display the chart
plt.show()

print("Chart saved to charts/monthly_temperature.png")
