#!/usr/bin/env python
"""
mapper_distance.py
Categorizes each trip into a distance bucket (0-2, 2-5, 5-10, 10-20, 20+ miles)
and emits fare/tip data for aggregation.

Output: "<distance_category>\t1,<fare_amount>,<tip_amount>,<trip_distance>"
"""
import sys

def categorize(distance):
    if distance <= 2:
        return "0-2mi"
    elif distance <= 5:
        return "2-5mi"
    elif distance <= 10:
        return "5-10mi"
    elif distance <= 20:
        return "10-20mi"
    else:
        return "20+mi"

for line in sys.stdin:
    line = line.strip()

    if line.startswith("VendorID"):
        continue

    fields = line.split(",")

    # 4=trip_distance, 10=fare_amount, 13=tip_amount
    if len(fields) < 17:
        continue

    try:
        trip_distance = float(fields[4])
        fare_amount = float(fields[10])
        tip_amount = float(fields[13])

        category = categorize(trip_distance)
        print(f"{category}\t1,{fare_amount},{tip_amount},{trip_distance}")
    except (ValueError, IndexError):
        continue
