import pandas as pd
import re

# convert unicode to latin1 if there are special symbols in movie titles
df = pd.read_csv("IMDb_dataset.csv", encoding='latin1')

# function to clean earnings to remove commas, currency symboles, and the string '(estimated)'
def clean_money(value):
    value = str(value)
    
    # remove "(estimated)" text
    value = value.replace('(estimated)', '')
    
    # Remove everything except digits, decimal points, and minus signs
    value = re.sub(r'[^\d\.\-]', '', value)
    
    # If empty after cleaning, return 0
    if value == '' or value == 'nan' or value == 'NaN':
        return 0.0
    
    try:
        return float(value)
    except:
        return 0.0
    
# a loop to apply the clean_money function to every row
df['gross_worldwide'] = df['gross_worldwide'].apply(clean_money)
df['budget'] = df['budget'].apply(clean_money)


# convert the date column to a format python understands
df['release_date'] = pd.to_datetime(df['release_date'], errors='coerce')
# Extract just the year so we can group things later
df['year'] = df['release_date'].dt.year


# A column to say 'True' if it's a US movie and 'False' if it isn't
# making a  'is_us' column by checking the string in 'countries_origin'
df['is_us'] = df['countries_origin'].str.contains('United States', na=False)


# sampling 10% of movies from each year
# to get more movies from years that have more movies
# and less movies from years that have less movies
df_clean = df.dropna(subset=['year', 'rating'])
df_sampled = df_clean.groupby('year', group_keys=False).apply(
    lambda x: x.sample(frac=0.10, random_state=1) # random_state = 1 ensures each run is consistent
)

#  DESCRIPTIVE ANALYTICS
print("--- AVERAGE EARNINGS ---")
# spliting the data into two buckets to compare them, US and Non-Us
us_movies = df_sampled[df_sampled['is_us'] == True]
non_us_movies = df_sampled[df_sampled['is_us'] == False]

avg_us = us_movies['gross_worldwide'].mean() # average gross worldwide of US movies
avg_non_us = non_us_movies['gross_worldwide'].mean() # average gross worldwide of non-US movies

print(f"Average Gross for US Movies: {avg_us}")
print(f"Average Gross for Non-US Movies: {avg_non_us}")

#  DIAGNOSTIC ANALYTICS
print("\n--- RATING VS EARNINGS ---")
# seeing if high rated movies (7.5+) earn more than low rated ones (below 5)
high_rated = df_sampled[df_sampled['rating'] >= 7.5]
low_rated = df_sampled[df_sampled['rating'] <= 5]

print(f"Average Gross Worldwide for High Rated (7.5+): {high_rated['gross_worldwide'].mean()}")
print(f"Average Gross Worldwide for Low Rated (0-5): {low_rated['gross_worldwide'].mean()}")

# saving result
df_sampled.to_csv('final_IMDb_dataset.csv', index=False)
