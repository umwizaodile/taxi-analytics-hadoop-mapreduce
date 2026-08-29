#!/usr/bin/env python
"""
mapper_daily.py
Extracts the day of week from each trip's pickup date and emits it as the key.
Uses Python's datetime to correctly compute day-of-week (Mon=0 ... Sun=6),
then labels it, and also tags weekday vs weekend for the comparison
required by the assignment.

Output: "<day_name>|<weekday_or_weekend>\t1"
"""
import sys
from datetime import datetime

DAY_NAMES = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]

for line in sys.stdin:
    line = line.strip()

    if line.startswith("VendorID"):
        continue

    fields = line.split(",")

    if len(fields) < 2:
        continue

    pickup_datetime = fields[1]

    try:
        # Parse "2025-01-01 00:15:30" format
        dt = datetime.strptime(pickup_datetime.split(".")[0], "%Y-%m-%d %H:%M:%S")
        day_index = dt.weekday()  # 0=Monday ... 6=Sunday
        day_name = DAY_NAMES[day_index]
        category = "Weekend" if day_index >= 5 else "Weekday"
        print(f"{day_name}|{category}\t1")
    except (ValueError, IndexError):
        continue
