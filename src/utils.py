import os
import pandas as pd
from datetime import datetime

def ensure_directories():
    dirs = ['data/raw', 'data/processed', 'notebooks']
    for d in dirs:
        if not os.path.exists(d):
            os.makedirs(d)
            print(f"✓ Created directory: {d}")

def save_to_raw(df, filename_prefix):
    ensure_directories()
    timestamp = datetime.now().strftime("%Y%m%d_%H%M")
    path = f"data/raw/{filename_prefix}_{timestamp}.csv"
    df.to_csv(path, index=False)
    print(f"✓ Raw data saved to: {path}")
    return path

def clean_merged_data(df):
    df['Headline'] = df['Headline'].fillna("No significant news")
    
    df['Close_Price'] = pd.to_numeric(df['Close_Price'], errors='coerce')
    
    df = df.dropna(subset=['Close_Price'])
    
    return df

def get_data_path(filename):
    return os.path.join("data", filename)