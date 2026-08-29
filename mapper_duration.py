#!/usr/bin/env python
"""
mapper_duration.py
Computes trip duration (dropoff - pickup, in minutes) and categorizes it,
emitting fare/distance/tip data for aggregation per duration category.

Categories: 0-5min, 5-15min, 15-30min, 30-60min, 60min+

Output: "<duration_category>\t1,<fare_amount>,<tip_amount>,<trip_distance>"
"""
import sys
from datetime import datetime

def categorize(minutes):
    if minutes <= 5:
        return "0-5min"
    elif minutes <= 15:
        return "5-15min"
    elif minutes <= 30:
        return "15-30min"
    elif minutes <= 60:
        return "30-60min"
    else:
        return "60min+"

for line in sys.stdin:
    line = line.strip()

    if line.startswith("VendorID"):
        continue

    fields = line.split(",")

    # 1=pickup_datetime, 2=dropoff_datetime, 4=trip_distance, 10=fare_amount, 13=tip_amount
    if len(fields) < 17:
        continue

    try:
        pickup = datetime.strptime(fields[1].split(".")[0], "%Y-%m-%d %H:%M:%S")
        dropoff = datetime.strptime(fields[2].split(".")[0], "%Y-%m-%d %H:%M:%S")
        duration_minutes = (dropoff - pickup).total_seconds() / 60

        if duration_minutes <= 0:
            continue

        trip_distance = float(fields[4])
        fare_amount = float(fields[10])
        tip_amount = float(fields[13])

        category = categorize(duration_minutes)
        print(f"{category}\t1,{fare_amount},{tip_amount},{trip_distance}")
    except (ValueError, IndexError):
        continue
