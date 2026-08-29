#!/usr/bin/env python
"""
mapper_duration.py
Computes trip duration (in minutes) from pickup/dropoff timestamps,
categorizes the duration, and emits fare/distance/tip for aggregation.
Output: "<duration_category>\t1,<fare_amount>,<trip_distance>,<tip_amount>"
"""
import sys
from datetime import datetime

for line in sys.stdin:
    line = line.strip()
    if line.startswith("VendorID"):
        continue
    fields = line.split(",")
    # Column positions (from the original schema):
    # 1=pickup_datetime, 2=dropoff_datetime, 4=trip_distance,
    # 10=fare_amount, 13=tip_amount
    if len(fields) < 17:
        continue
    try:
        pickup_dt = datetime.strptime(fields[1].split(".")[0], "%Y-%m-%d %H:%M:%S")
        dropoff_dt = datetime.strptime(fields[2].split(".")[0], "%Y-%m-%d %H:%M:%S")
        trip_distance = float(fields[4])
        fare_amount = float(fields[10])
        tip_amount = float(fields[13])

        duration_min = (dropoff_dt - pickup_dt).total_seconds() / 60.0

        # Skip impossible durations (handled fully in anomaly detection later,
        # but exclude clearly broken records here so they don't skew averages)
        if duration_min <= 0 or duration_min > 180:
            continue

        if duration_min <= 5:
            category = "00-05 min"
        elif duration_min <= 15:
            category = "05-15 min"
        elif duration_min <= 30:
            category = "15-30 min"
        elif duration_min <= 60:
            category = "30-60 min"
        else:
            category = "60+ min"

        print(f"{category}\t1,{fare_amount},{trip_distance},{tip_amount}")
    except (ValueError, IndexError):
        continue
