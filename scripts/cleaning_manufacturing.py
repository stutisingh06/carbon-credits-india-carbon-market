import pandas as pd

# Load the World Bank dataset
df = pd.read_csv(
    r"C:\Users\MY HP\Desktop\carbon credit project\raw data\API_NV.IND.MANF.CD_DS2_en_csv_v2_397964.csv",
    skiprows=4
)

# Keep only India
df = df[df["Country Name"] == "India"]

# Keep required columns (2000–2024)
years = [str(i) for i in range(2000, 2025)]

df = df[["Country Name"] + years]

# Convert from wide to long format
df = df.melt(
    id_vars="Country Name",
    var_name="year",
    value_name="manufacturing_output"
)

# Rename column
df.rename(columns={"Country Name": "country"}, inplace=True)

# Convert data types
df["year"] = df["year"].astype(int)
df["manufacturing_output"] = pd.to_numeric(
    df["manufacturing_output"],
    errors="coerce"
)

# Remove missing values
df.dropna(inplace=True)

# Reset index
df.reset_index(drop=True, inplace=True)

# Save cleaned dataset
df.to_csv("cleaned_manufacturing.csv", index=False)

print(df.head())
print(df.tail())
print(df.shape)