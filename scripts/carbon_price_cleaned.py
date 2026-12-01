import pandas as pd
import re

# Load dataset
df = pd.read_csv(r"C:\Users\MY HP\Desktop\carbon credit project\raw data\carbon-pricing-initiatives.csv ")   # Replace with your file name

# Extract USD price from the current_price column
df["Carbon_Price_USD"] = (
    df["current_price_label"]
    .astype(str)
    .str.extract(r'US\$(\d+(?:,\d{3})*(?:\.\d+)?)')
)

# Remove commas and convert to numeric
df["Carbon_Price_USD"] = (
    df["Carbon_Price_USD"]
    .str.replace(",", "", regex=False)
    .astype(float)
)

# View result
print(df[["jurisdiction", "current_price_label", "Carbon_Price_USD"]].head())

# Save cleaned dataset
df.to_csv("carbon_price_cleaned.csv", index=False)