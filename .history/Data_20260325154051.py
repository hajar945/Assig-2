import pandas as pd

df = pd.read_csv("final_dataset.csv")

df = pd.DataFrame(data)

# Select 'Name' and 'Score' columns
filtered_df = df[['Name', 'Score']]
print(filtered_df)