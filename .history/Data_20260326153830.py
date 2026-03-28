import pandas as pd

# load without the weird characters and symbols
df = pd.read_csv("final_dataset.csv", encoding='latin1')

# clean numeric columns. remove $ and commas
for col in ['gross_worldwide', 'budget']:
    df[col] = (
        df[col].astype(str)                      # make sure it's string
        .str.replace(r'[^0-9.]', '', regex=True) # remove $ , etc
    )
    df[col] = pd.to_numeric(df[col], errors='coerce')  # convert to numbers

# convert 'release_date' to datetime objects
df['release_date'] = pd.to_datetime(df['release_date'])


# Filter rows
df_filtered = df.loc[
    df['countries_origin'].str.contains('United States', na=False), # US films only
    ['release_date','title','rating','budget','gross_worldwide']
]

# a correlation matrix (as a new DataFrame) where 
#   each value indicates the strength and direction 
#       of the relationship between a pair of columns
df_filtered[['rating', 'gross_worldwide']].corr()

# group movies by rating ranges, then calculate the average gross for each group
df_filtered.groupby(pd.cut(df_filtered['rating'], bins=[0,6,7,8,10]))['gross_worldwide'].mean()


# sort the 'release_date' by descending
df_filtered = df_filtered.sort_values(by='release_date', ascending=False)

# extracting only the year from the release_date
df_filtered['year'] = df_filtered['release_date'].dt.year

# perform proportional stratified sampling (at MOST 10 of each release_date)
df_filtered = df_filtered.groupby('year', group_keys=False).apply(
    lambda x: x.sample(n=min(len(x), 10), random_state=42)
)    

# correlation
print(df_filtered[['rating', 'gross_worldwide']].corr())

# grouped averages
print(
    df_filtered.groupby(
        pd.cut(df_filtered['rating'], bins=[0,6,7,8,10])
    )['gross_worldwide'].mean()
)

# print(df_filtered)

# save to a seperate CSV
df_filtered.to_csv('final_dataset_filtered.csv', index=False)