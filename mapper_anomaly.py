#!/usr/bin/env python
"""
mapper_anomaly.py
Flags suspicious taxi trip records across several anomaly types:
invalid distance, invalid fare, invalid passenger count, impossible
duration, and extreme fare-per-mile. A single record can trigger more
than one anomaly type, so each triggered type is emitted separately.
Also emits a TOTAL_RECORDS count so the reducer can compute percentages.
Output: "<anomaly_type>\t1"
"""
import sys
from datetime import datetime

for line in sys.stdin:
    line = line.strip()
    if line.startswith("VendorID"):
        continue
    fields = line.split(",")
    # Column positions (from the original schema):
    # 1=pickup_datetime, 2=dropoff_datetime, 3=passenger_count,
    # 4=trip_distance, 10=fare_amount
    if len(fields) < 17:
        continue

    print("TOTAL_RECORDS\t1")

    # --- Invalid passenger count ---
    try:
        passenger_count = int(float(fields[3]))
        if passenger_count <= 0 or passenger_count > 6:
            print("invalid_passenger_count\t1")
    except (ValueError, IndexError):
        print("invalid_passenger_count\t1")

    # --- Invalid distance ---
    distance_ok = True
    trip_distance = None
    try:
        trip_distance = float(fields[4])
        if trip_distance <= 0 or trip_distance > 100:
            print("invalid_distance\t1")
            distance_ok = False
    except (ValueError, IndexError):
        print("invalid_distance\t1")
        distance_ok = False

    # --- Invalid fare ---
    fare_ok = True
    fare_amount = None
    try:
        fare_amount = float(fields[10])
        if fare_amount <= 0 or fare_amount > 500:
            print("invalid_fare\t1")
            fare_ok = False
    except (ValueError, IndexError):
        print("invalid_fare\t1")
        fare_ok = False

    # --- Impossible duration ---
    duration_min = None
    try:
        pickup_dt = datetime.strptime(fields[1].split(".")[0], "%Y-%m-%d %H:%M:%S")
        dropoff_dt = datetime.strptime(fields[2].split(".")[0], "%Y-%m-%d %H:%M:%S")
        duration_min = (dropoff_dt - pickup_dt).total_seconds() / 60.0
        if duration_min <= 0 or duration_min > 180:
            print("impossible_duration\t1")
    except (ValueError, IndexError):
        print("impossible_duration\t1")

    # --- Extreme fare-per-mile (only meaningful if distance/fare parsed and valid) ---
    if distance_ok and fare_ok and trip_distance and trip_distance > 0:
        fare_per_mile = fare_amount / trip_distance
        if fare_per_mile > 50:
            print("extreme_fare_per_mile\t1")
