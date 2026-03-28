import pandas as pd
import numpy as np

# Load data
df = pd.read_csv("final_dataset.csv", encoding='latin1')

# Clean numeric columns
for col in ['gross_worldwide', 'budget']:
    # MODIFICATION: Using .replace with regex and then fillna(0) to ensure numeric conversion works even with empty strings.
    df[col] = pd.to_numeric(df[col].astype(str).str.replace(r'[^0-9.]', '', regex=True), errors='coerce').fillna(0)

# Convert 'release_date'
df['release_date'] = pd.to_datetime(df['release_date'], errors='coerce')

# --- HYPOTHESIS DATA PREPARATION ---
# MODIFICATION: We create 'is_us' BEFORE sampling and ensure we handle missing country data as 'False'.
df['is_us'] = df['countries_origin'].str.contains('United States', na=False)
df['year'] = df['release_date'].dt.year

# --- SAMPLING ---
# MODIFICATION: Dropping only rows that are missing 'year' or 'rating', as we need those for the specific assignment requirements.
df_clean = df.dropna(subset=['year', 'rating'])

# Perform sampling (Grouping by year and is_us to ensure both exist in the sample)
df_sampled = df_clean.groupby(['year', 'is_us'], group_keys=False).apply(
    lambda x: x.sample(n=min(len(x), 5), random_state=42)
)

# --- DESCRIPTIVE & DIAGNOSTIC ANALYTICS ---

print("Correlation Matrix (Rating vs Gross):")
print(df_sampled[['rating', 'gross_worldwide']].corr())

# FIX: We check if the column exists before grouping to prevent the KeyError
if 'is_us' in df_sampled.columns:
    diagnostic_comparison = df_sampled.groupby('is_us')['gross_worldwide'].mean()
    print("\nAverage Gross: US (True) vs Non-US (False):")
    print(diagnostic_comparison)
else:
    print("\nError: 'is_us' column was lost during processing.")

# Hidden Patterns: Rating Tiers vs Origin
# MODIFICATION: Added 'observed=False' to the groupby to handle categorical bins more cleanly in newer pandas versions.
rating_bins = pd.cut(df_sampled['rating'], bins=[0,6,7,8,10])
pivot_analysis = df_sampled.groupby([rating_bins, 'is_us'], observed=False)['gross_worldwide'].mean().unstack()

print("\nEarnings by Rating Tier and Origin:")
print(pivot_analysis)

# Save
df_sampled.to_csv('final_dataset_processed.csv', index=False)