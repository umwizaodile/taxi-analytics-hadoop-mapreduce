#!/usr/bin/env python
"""
reducer_daily.py
Sums trip counts per day-of-week (also tagged Weekday/Weekend).

Input:  "<day_name>|<category>\t1"  (sorted by key)
Output: "<day_name>\t<category>\t<trip_count>"
"""
import sys

current_key = None
current_count = 0

def emit(key, count):
    if key is None:
        return
    day_name, category = key.split("|")
    print(f"{day_name}\t{category}\t{count}")

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    key, count = line.split("\t")
    count = int(count)

    if current_key == key:
        current_count += count
    else:
        emit(current_key, current_count)
        current_key = key
        current_count = count

emit(current_key, current_count)
