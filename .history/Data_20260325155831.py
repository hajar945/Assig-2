import pandas as pd

df = pd.read_csv("final_dataset.csv")


# Select a subset of columns
df_filtered = df[['countries_origins', 'title']]

print(df_filtered)