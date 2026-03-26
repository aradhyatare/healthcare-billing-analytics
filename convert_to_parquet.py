import pandas as pd
import os

print("Converting CSVs to Parquet format...")

# Create a new directory to act as our 'Data Lake'
os.makedirs('data_lake', exist_ok=True)

files = ['providers', 'patients', 'claims']

for file in files:
    print(f"Reading {file}.csv...")
    # Read the CSV (forcing NPI and zip codes to strings to avoid our previous error!)
    df = pd.read_csv(f'seeds/{file}.csv', dtype={'npi': str, 'zip_code': str})
    
    # Write to Parquet with snappy compression
    parquet_path = f'data_lake/{file}.parquet'
    df.to_parquet(parquet_path, engine='pyarrow', compression='snappy')
    print(f"✅ Saved to {parquet_path}")

print("Conversion complete. You can now delete the seeds folder if you want!")