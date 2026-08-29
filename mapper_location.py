#!/usr/bin/env python
"""
mapper_location.py
Reads taxi trip CSV lines, extracts the pickup location ID (PULocationID)
along with fare, tip, and distance, and emits them keyed by location.

Output format: "<PULocationID>\t1,<fare_amount>,<tip_amount>,<trip_distance>"
This lets the Reducer compute: trip count, total fare, total tips, avg distance
all in one pass.
"""
import sys

for line in sys.stdin:
    line = line.strip()

    if line.startswith("VendorID"):
        continue

    fields = line.split(",")

    # Column positions (from the original schema):
    # 4=trip_distance, 7=PULocationID, 10=fare_amount, 13=tip_amount
    if len(fields) < 17:
        continue

    try:
        trip_distance = float(fields[4])
        pu_location = fields[7]
        fare_amount = float(fields[10])
        tip_amount = float(fields[13])

        # Emit: location -> 1 trip, fare, tip, distance
        print(f"{pu_location}\t1,{fare_amount},{tip_amount},{trip_distance}")
    except (ValueError, IndexError):
        continue
