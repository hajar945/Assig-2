import pandas as pd

df = pd.read_csv("weather_data.csv")

print(df.shape)   # shows (rows, columns)
print(df.head())  # shows first 5 rows