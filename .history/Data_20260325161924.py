import pandas as pd

df = pd.read_csv("final_dataset.csv")


# Select a subset of columns
df_filtered = df[
    (df['countries_origin'].str.contains('United States', na=False)) &
    (df['gross_worldwide'].notnull())
]
# Write the updated dataFrame back to a filtered csv
df_filtered.to_csv('final_dataset_filtered.csv', index=False)
print(df_filtered)