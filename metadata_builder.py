import pandas as pd

df = pd.read_csv("data/SampleSuperstore.csv")

value_to_column = {}
for col in df.columns:
    if df[col].dtype == "object":
        unique_values = df[col].dropna().unique()
        for value in unique_values:
            value_to_column[str(value).lower()] = col

print("Metadata Created")

print(value_to_column.get("california"))
print(value_to_column.get("west"))
print(value_to_column.get("technology"))