import pandas as pd

df = pd.read_csv("final_dataset.csv")

# Example DataFrame
data = {'countries_origin': ['United States'], 
        'gross_worldwide': [25, 32, 45], 
        'rating': [85, 90, 78]}

# Select 'Name' and 'Score' columns
filtered_df = df[['title', 'rating', 'gross_worldwide','countries_origin']]
print(filtered_df)