import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv(r"C:\Users\MY HP\Desktop\carbon credit project\clean data\cleaned_climatewatch.csv")

# Top 10 Emission Sectors (2023)

top10 = (
    df.groupby("Sector")["2023"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Emission Sectors")
print(top10)

plt.figure(figsize=(12,6))
plt.bar(top10.index, top10.values)

plt.title("Top 10 Emission Sectors (2023)")
plt.xlabel("Sector")
plt.ylabel("Emissions (MtCO₂e)")
plt.xticks(rotation=45, ha="right")
plt.grid(axis="y")

plt.tight_layout()
plt.savefig("Top10_Sectors.png", dpi=300)
plt.show()

# Major Sector Comparison

major_sectors = [
    "Energy",
    "Industrial Processes",
    "Agriculture",
    "Transportation",
    "Waste"
]

major = df[df["Sector"].isin(major_sectors)]

major = major.groupby("Sector")["2023"].sum()

print("\nMajor Sector Comparison")
print(major)

plt.figure(figsize=(8,5))

plt.bar(
    major.index,
    major.values,
    color=["red","orange","green","blue","purple"]
)

plt.title("Major Emission Sectors (2023)")
plt.xlabel("Sector")
plt.ylabel("Emissions (MtCO₂e)")
plt.grid(axis="y")

plt.tight_layout()
plt.savefig("Major_Sectors.png", dpi=300)
plt.show()

# Sector-wise Pie Chart

sector = df.groupby("Sector")["2023"].sum().reset_index()

# Remove sectors with negative values
sector = sector[sector["2023"] > 0]

# Remove total rows (recommended)
sector = sector[
    ~sector["Sector"].isin([
        "Total excluding LULUCF",
        "Total including LULUCF"
    ])
]

plt.figure(figsize=(10,8))

# Optional: explode the largest slice
explode = [0.08 if x == sector["2023"].max() else 0 for x in sector["2023"]]

plt.pie(
    sector["2023"],
    labels=sector["Sector"],
    autopct="%1.1f%%",
    startangle=90,
    explode=explode,
    shadow=True
)

plt.title("Sector-wise Share of Greenhouse Gas Emissions (2023)")

plt.axis("equal")   # Makes the pie chart circular

plt.tight_layout()

plt.savefig("Sector_PieChart.png", dpi=300)

plt.show()

print("\nAnalysis Completed Successfully!")