import pandas as pd

df = pd.read_csv("final_dataset.csv")


# Select a subset of columns
df_filtered = df[['countries_origin', 'title']]
# Write the updated DataFrame back to the CSV
df_filtered.to_csv('your_file.csv', index=False)
print(df_filtered)