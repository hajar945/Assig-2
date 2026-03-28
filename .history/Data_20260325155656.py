import pandas as pd

df = pd.read_csv("final_dataset.csv")


# Select a subset of columns
df_filtered = df_full[['Name', 'Score']]
print(df_filtered)