#!/usr/bin/env python
"""
reducer_hourly.py
Receives sorted (hour, 1) pairs from the Mapper (via Hadoop's Shuffle and Sort).
Because Hadoop Streaming sorts by key, all lines for the same hour arrive
consecutively, so we can sum them with a simple running total and only
print the result when the hour changes.

Input:  "<hour>\t1"  (sorted by hour)
Output: "<hour>\t<total_trip_count>"
"""
import sys

current_hour = None
current_count = 0

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    hour, count = line.split("\t")
    count = int(count)

    if current_hour == hour:
        # Same hour as the previous line -> keep accumulating
        current_count += count
    else:
        # New hour encountered -> print the previous hour's total first
        if current_hour is not None:
            print(f"{current_hour}\t{current_count}")
        current_hour = hour
        current_count = count

# Print the very last hour's total (loop ends before printing it otherwise)
if current_hour is not None:
    print(f"{current_hour}\t{current_count}")
