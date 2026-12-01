import pandas as pd

# Load dataset
df = pd.read_csv(r"C:\Users\MY HP\Desktop\carbon credit project\raw data\CW_HistoricalEmissions_ClimateWatch.csv")

# Keep only India
df = df[df["Country"] == "IND"]

# Keep only All GHG
df = df[df["Gas"] == "All GHG"]

# Remove Source column
df = df.drop(columns=["Source"])

# Reset index
df.reset_index(drop=True, inplace=True)

# Save cleaned dataset
df.to_csv("cleaned_climatewatch.csv", index=False)

print(df.head())
print(df.shape)