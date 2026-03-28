import pandas as pd

# 1. LOAD THE DATA
# We use latin1 just in case there are special symbols in movie titles
df = pd.read_csv("final_dataset.csv", encoding='latin1')

# 2. CLEAN THE NUMBERS (The "Slow and Easy" Way)
# Instead of complex regex, we just treat everything as a string and fix it
def clean_money(value):
    value = str(value)
    value = value.replace('$', '')
    value = value.replace(',', '')
    # If the cell is empty or has text, return 0
    try:
        return float(value)
    except:
        return 0.0

# MODIFICATION: Using a simple loop to apply our clean_money function to every row
df['gross_worldwide'] = df['gross_worldwide'].apply(clean_money)
df['budget'] = df['budget'].apply(clean_money)

# 3. DATE AND YEAR
# Convert the date column to a format Python understands
df['release_date'] = pd.to_datetime(df['release_date'], errors='coerce')
# Extract just the year so we can group things later
df['year'] = df['release_date'].dt.year

# 4. PREPARE THE HYPOTHESIS COLUMN
# We need a column that says True if it's a US movie, and False if it's not
# MODIFICATION: Created 'is_us' column using a simple string check
df['is_us'] = df['countries_origin'].str.contains('United States', na=False)

# 5. SIMPLE SAMPLING (The "Manual" Way)
# The assignment asks for a sample. Let's just take 5000 random rows 
# from the ones that actually have a year and a rating.
df_clean = df.dropna(subset=['year', 'rating'])
df_sampled = df_clean.sample(n=5000, random_state=42)

# 6. DESCRIPTIVE ANALYTICS (Basic Statistics)
print("--- AVERAGE EARNINGS ---")
# MODIFICATION: Split the data into two simple buckets to compare them
us_movies = df_sampled[df_sampled['is_us'] == True]
non_us_movies = df_sampled[df_sampled['is_us'] == False]

avg_us = us_movies['gross_worldwide'].mean()
avg_non_us = non_us_movies['gross_worldwide'].mean()

print(f"Average Gross for US Movies: {avg_us}")
print(f"Average Gross for Non-US Movies: {avg_non_us}")

# 7. DIAGNOSTIC ANALYTICS (Finding Patterns)
print("\n--- RATING VS EARNINGS ---")
# Let's see if high rated movies (8+) earn more than low rated ones (below 5)
high_rated = df_sampled[df_sampled['rating'] >= 8]
low_rated = df_sampled[df_sampled['rating'] <= 5]

print(f"Average Gross for High Rated (8+): {high_rated['gross_worldwide'].mean()}")
print(f"Average Gross for Low Rated (0-5): {low_rated['gross_worldwide'].mean()}")

# 8. SAVE THE RESULT
df_sampled.to_csv('final_dataset_simple.csv', index=False)
print("\nDone! Cleaned and sampled data has been saved.")