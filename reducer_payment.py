#!/usr/bin/env python
"""
reducer_payment.py
Aggregates trip count, total fare, total tip, and averages per payment type.

Input:  "<payment_type>\t1,<fare>,<tip>"  (sorted by payment_type)
Output: "<payment_type>\t<trip_count>\t<total_fare>\t<total_tip>\t<total_revenue>\t<avg_fare>\t<avg_tip>"
"""
import sys

current_type = None
trip_count = 0
total_fare = 0.0
total_tip = 0.0

def emit(ptype, count, fare, tip):
    if count == 0:
        return
    total_revenue = fare + tip
    avg_fare = fare / count
    avg_tip = tip / count
    print(f"{ptype}\t{count}\t{fare:.2f}\t{tip:.2f}\t{total_revenue:.2f}\t{avg_fare:.2f}\t{avg_tip:.2f}")

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    ptype, values = line.split("\t")
    count, fare, tip = values.split(",")
    count = int(count)
    fare = float(fare)
    tip = float(tip)

    if current_type == ptype:
        trip_count += count
        total_fare += fare
        total_tip += tip
    else:
        emit(current_type, trip_count, total_fare, total_tip)
        current_type = ptype
        trip_count = count
        total_fare = fare
        total_tip = tip

emit(current_type, trip_count, total_fare, total_tip)
