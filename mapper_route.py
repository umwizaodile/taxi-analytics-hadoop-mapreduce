#!/usr/bin/env python
"""
mapper_route.py
Reads taxi trip CSV lines, builds a route key from PULocationID -> DOLocationID,
and emits trip count + fare + total revenue for that route.
Output format: "<PULocationID>_<DOLocationID>\t1,<fare_amount>,<total_amount>"
"""
import sys
for line in sys.stdin:
    line = line.strip()
    if line.startswith("VendorID"):
        continue
    fields = line.split(",")
    # Column positions (from the original schema):
    # 7=PULocationID, 8=DOLocationID, 10=fare_amount, 16=total_amount
    if len(fields) < 17:
        continue
    try:
        pu_location = fields[7]
        do_location = fields[8]
        fare_amount = float(fields[10])
        total_amount = float(fields[16])
        route_key = f"{pu_location}_{do_location}"
        # Emit: route -> 1 trip, fare, total revenue
        print(f"{route_key}\t1,{fare_amount},{total_amount}")
    except (ValueError, IndexError):
        continue
