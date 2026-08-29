"""
Creates a representative sample (~500,000 rows) from the cleaned taxi data,
drawing proportionally from all 3 months, for reliable Hadoop Streaming processing
on a single-node Windows setup.

Run with: py -3.11 make_sample.py
"""
import pandas as pd
import os

input_dir = r"C:\Users\user\Downloads\taxi_cleaned"
output_path = r"C:\Users\user\Downloads\taxi_sample_500k.csv"

files = [
    "yellow_tripdata_2025-01_cleaned.csv",
    "yellow_tripdata_2025-02_cleaned.csv",
    "yellow_tripdata_2025-03_cleaned.csv",
]

TARGET_TOTAL = 500_000
per_file = TARGET_TOTAL // len(files)

samples = []
for f in files:
    path = os.path.join(input_dir, f)
    df = pd.read_csv(path)
    sample = df.sample(n=min(per_file, len(df)), random_state=42)
    samples.append(sample)
    print(f"{f}: sampled {len(sample):,} rows from {len(df):,} total")

combined = pd.concat(samples, ignore_index=True)
combined.to_csv(output_path, index=False)
print(f"\nTotal sample size: {len(combined):,} rows")
print(f"Saved to: {output_path}")
