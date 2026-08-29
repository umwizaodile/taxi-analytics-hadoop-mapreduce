#!/usr/bin/env python
"""
reducer_top_revenue.py  (Stage 2, Job 2 of the multi-stage MapReduce)

Because the Mapper tagged every record with the same key "ALL", all zone
records arrive at THIS single Reducer. That lets us safely sort across
the entire dataset (something a normal Reducer, which only sees one key
group at a time, cannot do) and print the true global Top 10 zones by
total revenue.
"""
import sys

records = []

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue

    # Each line: "ALL\t<location>\t<count>\t<fare>\t<tip>\t<revenue>\t<avg_fare>\t<avg_distance>"
    parts = line.split("\t")
    if len(parts) < 8:
        continue

    _, location, count, fare, tip, revenue, avg_fare, avg_distance = parts
    try:
        records.append((location, int(count), float(fare), float(tip),
                         float(revenue), float(avg_fare), float(avg_distance)))
    except ValueError:
        continue

# Sort all zone records by total_revenue (index 4), descending
records.sort(key=lambda r: r[4], reverse=True)

print("Rank\tLocationID\tTripCount\tTotalFare\tTotalTip\tTotalRevenue\tAvgFare\tAvgDistance")
for rank, r in enumerate(records[:10], start=1):
    location, count, fare, tip, revenue, avg_fare, avg_distance = r
    print(f"{rank}\t{location}\t{count}\t{fare:.2f}\t{tip:.2f}\t{revenue:.2f}\t{avg_fare:.2f}\t{avg_distance:.2f}")
