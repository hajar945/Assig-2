import pandas as pd

df = pd.read_csv("final_dataset.csv")


data = {
    'countries_origin': ['United States']
    }
# Select a subset of columns
df_filtered = df_full[['Name', 'Score']]
print(df_filtered)