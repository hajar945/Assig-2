import pandas as pd
import numpy as np

# load without the weird characters and symbols
df = pd.read_csv("final_dataset.csv", encoding='latin1')

# clean numeric columns. remove $ and commas
for col in ['gross_worldwide', 'budget']:
    # MODIFICATION: Added .fillna('0') to prevent errors on empty cells during string manipulation
    df[col] = (
        df[col].astype(str).fillna('0')
        .str.replace(r'[^0-9.]', '', regex=True)
    )
    df[col] = pd.to_numeric(df[col], errors='coerce')

# convert 'release_date' to datetime objects
df['release_date'] = pd.to_datetime(df['release_date'], errors='coerce')

# ------ HYPOTHESIS DATA PREPARATION ------
# REDACTION: Removed the line that deleted non-US films; we need them to compare US vs. Non-US earnings as per your hypothesis.
# MODIFICATION: Added a boolean column 'is_us' to categorize movies for diagnostic analytics.
df['is_us'] = df['countries_origin'].str.contains('United States', na=False)

# FEATURE ENGINEERING: Extract year for sampling
df['year'] = df['release_date'].dt.year

# --------- SAMPLING ---------
# MODIFICATION: Changed sampling to include 'is_us' in the group to ensure we have a mix of US and International films in our sample.
df_sampled = df.dropna(subset=['year', 'gross_worldwide', 'rating']).groupby(['year', 'is_us'], group_keys=False).apply(
    lambda x: x.sample(n=min(len(x), 5), random_state=42)
)

# ------ DESCRIPTIVE & DIAGNOSTIC ANALYTICS ------

# 1. Descriptive: Correlation between Rating and Gross (Overall)
print("Correlation Matrix (Rating vs Gross):")
print(df_sampled[['rating', 'gross_worldwide']].corr())

# 2. Diagnostic: Comparison of US vs Non-US (Testing your Hypothesis)
# MODIFICATION: Added a grouping by 'is_us' to actually test the "Country of Origin" part of your hypothesis.
diagnostic_comparison = df_sampled.groupby('is_us')['gross_worldwide'].mean()
print("\nAverage Gross: US (True) vs Non-US (False):")
print(diagnostic_comparison)

# 3. Hidden Patterns: Rating Tiers vs Origin
# MODIFICATION: Combined rating bins and country of origin to find deeper patterns in earnings.
pivot_analysis = df_sampled.groupby([pd.cut(df_sampled['rating'], bins=[0,6,7,8,10]), 'is_us'])['gross_worldwide'].mean().unstack()
print("\nEarnings by Rating Tier and Origin:")
print(pivot_analysis)

# save to a separate CSV
df_sampled.to_csv('final_dataset_processed.csv', index=False)