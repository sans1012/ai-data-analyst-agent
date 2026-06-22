import pandas as pd


df = pd.read_csv("data/SampleSuperstore.csv")

print('\n Shape: ')
print(df.shape)

print('\n Columns: ')
print(df.columns.tolist())
