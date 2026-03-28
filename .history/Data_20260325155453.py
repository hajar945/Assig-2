import pandas as pd

df = pd.read_csv("final_dataset.csv")


data = {
    'countries_origin': ['United States']}

# filter dataframe
# display(data.loc[(data['Salary']>=100000) & (data['Age']< 40) & (data['JOB'].str.startswith('D')),
 #                   ['Name','JOB']])


display(df.loc[df['countries_origin'])
# Select 'Name' and 'Score' columns
filtered_df = df[['title', 'rating', 'gross_worldwide','countries_origin']]
print(filtered_df)