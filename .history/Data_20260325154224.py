import pandas as pd

df = pd.read_csv("final_dataset.csv")

# Example DataFrame
data = {'countries_origin': ['United States', 'Bob', 'Charlie'], 
        'Age': [25, 32, 45], 
        'Score': [85, 90, 78]}

# Select 'Name' and 'Score' columns
filtered_df = df[['Name', 'Score']]
print(filtered_df)