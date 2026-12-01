import pandas as pd

# Load cleaned datasets
co2 = pd.read_csv(r"C:\Users\MY HP\Desktop\carbon credit project\clean data\cleaned_co2.csv")
man = pd.read_csv(r"C:\Users\MY HP\Desktop\carbon credit project\clean data\cleaned_manufacturing.csv")

# Merge datasets
merged = pd.merge(
    co2,
    man,
    on=["country", "year"],
    how="inner"
)

# Calculate Emission Intensity
merged["emission_intensity"] = (
    merged["co2"] /
    merged["manufacturing_output"]
)

# Display data
print(merged.head())
print(merged.shape)

# Save merged dataset
merged.to_csv("final_dataset.csv", index=False)

print("Merged dataset saved successfully!")