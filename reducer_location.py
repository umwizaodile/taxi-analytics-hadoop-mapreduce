#!/usr/bin/env python
"""
reducer_location.py
Aggregates per-location statistics: trip count, total fare, total tips,
total revenue (fare+tip), average fare, average distance.

Input:  "<location>\t1,<fare>,<tip>,<distance>"  (sorted by location)
Output: "<location>\t<trip_count>\t<total_fare>\t<total_tips>\t<total_revenue>\t<avg_fare>\t<avg_distance>"
"""
import sys

current_location = None
trip_count = 0
total_fare = 0.0
total_tip = 0.0
total_distance = 0.0

def emit(location, count, fare, tip, distance):
    if count == 0:
        return
    total_revenue = fare + tip
    avg_fare = fare / count
    avg_distance = distance / count
    print(f"{location}\t{count}\t{fare:.2f}\t{tip:.2f}\t{total_revenue:.2f}\t{avg_fare:.2f}\t{avg_distance:.2f}")

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    location, values = line.split("\t")
    count, fare, tip, distance = values.split(",")
    count = int(count)
    fare = float(fare)
    tip = float(tip)
    distance = float(distance)

    if current_location == location:
        trip_count += count
        total_fare += fare
        total_tip += tip
        total_distance += distance
    else:
        emit(current_location, trip_count, total_fare, total_tip, total_distance)
        current_location = location
        trip_count = count
        total_fare = fare
        total_tip = tip
        total_distance = distance

# Emit the final location
emit(current_location, trip_count, total_fare, total_tip, total_distance)
