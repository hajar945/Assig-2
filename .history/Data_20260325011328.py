import pandas as pd

df = pd.read_csv("final_dataset.csv")

print(df.shape)   # shows (rows, columns)
print(df.head())  # shows first 5 rows