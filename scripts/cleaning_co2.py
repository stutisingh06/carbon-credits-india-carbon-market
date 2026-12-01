import pandas as pd
import os

# Load dataset
df = pd.read_csv(r"C:\Users\MY HP\Desktop\carbon credit project\raw data\owid-co2-data.csv")

print("Original Shape:", df.shape)

# Keep required columns
df = df[[
    "country",
    "year",
    "co2",
    "co2_per_capita",
    "population",
    "gdp"
]]

# Filter India
df = df[df["country"] == "India"]

print("After India Filter:", df.shape)

# Keep data from 2000 onwards
df = df[df["year"] >= 2000]

print("After Year Filter:", df.shape)

# Remove missing values
df = df.dropna()

print("After Drop NA:", df.shape)

# Show where file will be saved
print("Current Folder:", os.getcwd())

# Save file
output_file = "cleaned_co2.csv"
df.to_csv(output_file, index=False)

print("Saved Successfully!")
print("Saved at:", os.path.abspath(output_file))