import pandas as pd
import time
import psutil
import os

process = psutil.Process(os.getpid())
mem_before = process.memory_info().rss / (1024 * 1024)  # MB

start = time.time()

path = r"C:\Users\user\Downloads\taxi_sample_500k.csv"
total_size_bytes = os.path.getsize(path)

df = pd.read_csv(path, usecols=["tpep_pickup_datetime"])
total_records = len(df)

df["hour"] = pd.to_datetime(df["tpep_pickup_datetime"]).dt.hour
hourly_counts = df.groupby("hour").size().sort_index()

end = time.time()
mem_after = process.memory_info().rss / (1024 * 1024)  # MB

print(hourly_counts)
print()
print(f"Dataset size: {total_size_bytes / (1024*1024):.2f} MB")
print(f"Number of records: {total_records:,}")
print(f"Execution time: {end - start:.2f} seconds")
print(f"Memory used (approx): {mem_after - mem_before:.2f} MB (peak RSS: {mem_after:.2f} MB)")
