import pandas as pd

df = pd.read_csv("final_dataset.csv")


df_filtered = df.loc[
    (df['countries_origin'].str.contains('United States|USA|US', na=False)) &
    (df['gross_worldwide'].notnull()),
    ['countries_origin', 'title', 'rating', 'gross_worldwide']
]

print(df_filtered)
# Write the updated dataFrame back to a filtered csv
df_filtered.to_csv('final_dataset_filtered.csv', index=False)
print(df_filtered)