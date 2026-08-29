#!/usr/bin/env python
"""
mapper_hourly.py
Reads taxi trip CSV lines from stdin, extracts the pickup HOUR (0-23)
from tpep_pickup_datetime, and emits (hour, 1) key-value pairs.

Input:  a line of the cleaned taxi CSV (comma-separated)
Output: "<hour>\t1"  for each valid trip record
"""
import sys

for line in sys.stdin:
    line = line.strip()

    # Skip the header row
    if line.startswith("VendorID"):
        continue

    fields = line.split(",")

    # tpep_pickup_datetime is column index 1
    if len(fields) < 2:
        continue

    pickup_datetime = fields[1]

    # Expected format: "2025-01-01 00:15:30" -> we need the hour part
    try:
        # Split "2025-01-01 00:15:30" into date part and time part
        time_part = pickup_datetime.split(" ")[1]  # "00:15:30"
        hour = time_part.split(":")[0]              # "00"
        hour = int(hour)  # validate it's a real number 0-23
        if 0 <= hour <= 23:
            print(f"{hour}\t1")
    except (IndexError, ValueError):
        # Skip malformed timestamp, don't crash the whole job
        continue
