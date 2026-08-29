#!/usr/bin/env python
"""
reducer_route.py
Aggregates route-level stats: trip count, total fare, total revenue.
Output format: "<PULocationID>_<DOLocationID>\t<trip_count>\t<total_fare>\t<total_revenue>"
"""
import sys

current_route = None
trip_count = 0
total_fare = 0.0
total_revenue = 0.0

def emit(route, count, fare, revenue):
    print(f"{route}\t{count}\t{fare:.2f}\t{revenue:.2f}")

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    try:
        route, values = line.split("\t")
        count_str, fare_str, revenue_str = values.split(",")
        count = int(count_str)
        fare = float(fare_str)
        revenue = float(revenue_str)
    except (ValueError, IndexError):
        continue

    if current_route == route:
        trip_count += count
        total_fare += fare
        total_revenue += revenue
    else:
        if current_route is not None:
            emit(current_route, trip_count, total_fare, total_revenue)
        current_route = route
        trip_count = count
        total_fare = fare
        total_revenue = revenue

if current_route is not None:
    emit(current_route, trip_count, total_fare, total_revenue)
