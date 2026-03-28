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
    (df['countries_origin'].str.contains('United States', na=False)) & # only US films
    (df['rating'] >= 7) &     # with a rating of 7 or higher to be be considered high-rated
    (df['gross_worldwide'] >= 2 * df['budget']), # gross at least twice the budget
    ['release_date','countries_origin', 'title', 'rating', 'budget', 'gross_worldwide']
]

# sort the 'release_date' by descending
df_filtered = df_filtered.sort_values(by='release_date', ascending=False)

# perform proportional stratified sampling (at MOST 10 of each release_date)
df_sampled = df_filtered.groupby('release_date', group_keys=False).apply(
    lambda x: x.sample(n=min(len(x), 10), random_state=42)
)    
# sort the 'release_date' by descending
df_filtered = df_filtered.sort_values(by='release_date', ascending=False)


print(df_filtered)

# save to a seperate CSV
df_filtered.to_csv('final_dataset_filtered.csv', index=False)