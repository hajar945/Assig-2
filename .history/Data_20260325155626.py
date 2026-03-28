import pandas as pd

df = pd.read_csv("final_dataset.csv")


data = {
    'countries_origin': ['United States']
    }

    
newdf = df.filter(items=['countries_origin'])