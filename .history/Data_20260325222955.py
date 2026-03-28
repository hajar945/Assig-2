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
    (df['gross_worldwide'] >= 2 * df['budget']) & # gross at least twice the budget,  
    (df.sort_values(by='release_date', ascending=False)),
    ['release_date','countries_origin', 'title', 'rating', 'budget', 'gross_worldwide']
]



# 3. Sort the DataFrame by 'Date_Column' in ascending order
# The 'ascending=True' parameter is the default, but can be specified for clarity
#  df_sorted = df.sort_values(by='release_date', ascending=False)


print(df_filtered)

# save to a seperate CSV
df_filtered.to_csv('final_dataset_filtered.csv', index=False)