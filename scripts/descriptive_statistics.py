import pandas as pd

df = pd.read_csv(r"C:\Users\MY HP\Desktop\carbon credit project\clean data\final_dataset.csv")

print("\n===== Descriptive Statistics =====")
print(df.describe())

print("\n===== Missing Values =====")
print(df.isnull().sum())

print("\n===== Data Types =====")
print(df.dtypes)