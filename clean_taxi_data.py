"""
Cleans NYC TLC Yellow Taxi trip data for the Big Data assignment.
Reports the number and percentage of affected records for each issue,
rather than silently dropping data.

Run with: py -3.11 clean_taxi_data.py
"""
import pandas as pd
import os

input_dir = r"C:\Users\user\Downloads\taxi_csv"
output_dir = r"C:\Users\user\Downloads\taxi_cleaned"
os.makedirs(output_dir, exist_ok=True)

files = [
    "yellow_tripdata_2025-01.csv",
    "yellow_tripdata_2025-02.csv",
    "yellow_tripdata_2025-03.csv",
]

report_lines = []

def log(msg):
    print(msg)
    report_lines.append(msg)

for fname in files:
    path = os.path.join(input_dir, fname)
    log(f"\n=== Cleaning {fname} ===")
    df = pd.read_csv(path, parse_dates=["tpep_pickup_datetime", "tpep_dropoff_datetime"])
    original_count = len(df)
    log(f"Original records: {original_count:,}")

    # Track a boolean mask of "bad" rows for each rule (for reporting), start all False
    issues = {}

    # 1. Missing values in essential columns
    essential_cols = ["tpep_pickup_datetime", "tpep_dropoff_datetime", "passenger_count",
                       "trip_distance", "PULocationID", "DOLocationID", "fare_amount", "total_amount"]
    missing_mask = df[essential_cols].isna().any(axis=1)
    issues["missing_values"] = missing_mask

    # 2. Invalid passenger counts (0 or more than 6)
    passenger_mask = (df["passenger_count"].fillna(-1) <= 0) | (df["passenger_count"].fillna(-1) > 6)
    issues["invalid_passenger_count"] = passenger_mask

    # 3. Zero/negative trip distance
    distance_mask = df["trip_distance"] <= 0
    issues["invalid_distance"] = distance_mask

    # 4. Invalid fares (negative or zero fare, or zero total)
    fare_mask = (df["fare_amount"] <= 0) | (df["total_amount"] <= 0)
    issues["invalid_fare"] = fare_mask

    # 5. Invalid timestamps (dropoff before or equal to pickup)
    timestamp_mask = df["tpep_dropoff_datetime"] <= df["tpep_pickup_datetime"]
    issues["invalid_timestamps"] = timestamp_mask

    # 6. Duplicate records (exact duplicate rows)
    duplicate_mask = df.duplicated(keep="first")
    issues["duplicates"] = duplicate_mask

    # 7. Impossible trip durations (less than 30 seconds or more than 6 hours)
    duration_minutes = (df["tpep_dropoff_datetime"] - df["tpep_pickup_datetime"]).dt.total_seconds() / 60
    duration_mask = (duration_minutes < 0.5) | (duration_minutes > 360)
    issues["impossible_duration"] = duration_mask

    # Report each issue individually
    log("\nData quality issues found:")
    for name, mask in issues.items():
        count = mask.sum()
        pct = (count / original_count) * 100
        log(f"  {name:28s}: {count:>10,} records ({pct:5.2f}%)")

    # Combine all masks: a record is "bad" if it triggers ANY issue
    combined_bad_mask = pd.Series(False, index=df.index)
    for mask in issues.values():
        combined_bad_mask = combined_bad_mask | mask

    total_bad = combined_bad_mask.sum()
    total_bad_pct = (total_bad / original_count) * 100
    log(f"\n  TOTAL affected records (any issue): {total_bad:,} ({total_bad_pct:.2f}%)")

    # Keep only clean records
    df_clean = df[~combined_bad_mask].copy()
    final_count = len(df_clean)
    log(f"  Remaining clean records: {final_count:,} ({(final_count/original_count)*100:.2f}%)")

    out_path = os.path.join(output_dir, fname.replace(".csv", "_cleaned.csv"))
    df_clean.to_csv(out_path, index=False)
    log(f"  Saved cleaned file to: {out_path}")

# Save the full report to a text file
report_path = os.path.join(output_dir, "cleaning_report.txt")
with open(report_path, "w") as f:
    f.write("\n".join(report_lines))
print(f"\nFull cleaning report saved to: {report_path}")
