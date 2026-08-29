#!/usr/bin/env python
"""
reducer_anomaly.py
Aggregates counts per anomaly type (and TOTAL_RECORDS).
Output: "<anomaly_type>\t<count>"
"""
import sys

current_type = None
count = 0

def emit(anomaly_type, total):
    print(f"{anomaly_type}\t{total}")

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    try:
        anomaly_type, value = line.split("\t")
        value = int(value)
    except (ValueError, IndexError):
        continue

    if current_type == anomaly_type:
        count += value
    else:
        if current_type is not None:
            emit(current_type, count)
        current_type = anomaly_type
        count = value

if current_type is not None:
    emit(current_type, count)
