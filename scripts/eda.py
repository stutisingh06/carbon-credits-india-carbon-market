import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv(r"C:\Users\MY HP\Desktop\carbon credit project\clean data\final_dataset.csv")

# Graph 1
plt.figure(figsize=(10,6))
plt.plot(df["year"], df["co2"], marker="o")
plt.title("CO₂ Emissions Trend")
plt.grid(True)
plt.savefig("co2_trend.png")

# Graph 2
plt.figure(figsize=(10,6))
plt.plot(df["year"], df["manufacturing_output"], marker="o", color="green")
plt.title("Manufacturing Output Trend")
plt.grid(True)
plt.savefig("manufacturing_trend.png")

# Graph 3
plt.figure(figsize=(10,6))
plt.plot(df["year"], df["emission_intensity"], marker="o", color="red")
plt.title("Emission Intensity Trend")
plt.grid(True)
plt.savefig("emission_intensity.png")

# Graph 4
plt.figure(figsize=(8,6))
plt.scatter(df["manufacturing_output"], df["co2"])
plt.title("Manufacturing vs CO₂")
plt.grid(True)
plt.savefig("scatter_plot.png")

# Graph 5
plt.figure(figsize=(8,6))
sns.heatmap(
    df[[
        "co2",
        "co2_per_capita",
        "population",
        "gdp",
        "manufacturing_output",
        "emission_intensity"
    ]].corr(),
    annot=True,
    cmap="coolwarm"
)
plt.title("Correlation Heatmap")
plt.savefig("correlation_heatmap.png")

# Show all figures
plt.show()