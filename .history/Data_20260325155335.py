import pandas as pd

df = pd.read_csv("final_dataset.csv")


data = {
    'countries_origin': ['United States']}

# filter dataframe
display(dataFrame.loc[(dataFrame['Salary']>=100000) & (dataFrame['Age']< 40) & (dataFrame['JOB'].str.startswith('D')),
                    ['Name','JOB']])v
# Select 'Name' and 'Score' columns
filtered_df = df[['title', 'rating', 'gross_worldwide','countries_origin']]
print(filtered_df)