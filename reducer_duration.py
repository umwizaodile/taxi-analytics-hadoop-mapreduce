#!/usr/bin/env python
"""
reducer_duration.py
Aggregates trip count, total fare, total tip, and averages per duration category.

Input:  "<category>\t1,<fare>,<tip>,<distance>"  (sorted by category)
Output: "<category>\t<trip_count>\t<total_fare>\t<avg_fare>\t<avg_tip>\t<avg_distance>"
"""
import sys

current_cat = None
trip_count = 0
total_fare = 0.0
total_tip = 0.0
total_distance = 0.0

def emit(cat, count, fare, tip, distance):
    if count == 0:
        return
    avg_fare = fare / count
    avg_tip = tip / count
    avg_distance = distance / count
    print(f"{cat}\t{count}\t{fare:.2f}\t{avg_fare:.2f}\t{avg_tip:.2f}\t{avg_distance:.2f}")

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    cat, values = line.split("\t")
    count, fare, tip, distance = values.split(",")
    count = int(count)
    fare = float(fare)
    tip = float(tip)
    distance = float(distance)

    if current_cat == cat:
        trip_count += count
        total_fare += fare
        total_tip += tip
        total_distance += distance
    else:
        emit(current_cat, trip_count, total_fare, total_tip, total_distance)
        current_cat = cat
        trip_count = count
        total_fare = fare
        total_tip = tip
        total_distance = distance

emit(current_cat, trip_count, total_fare, total_tip, total_distance)
