import kagglehub
import pandas

# Download latest version
path = kagglehub.dataset_download("prasad22/weather-data")

print("Path to dataset files:", path)