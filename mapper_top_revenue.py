#!/usr/bin/env python
"""
mapper_top_revenue.py  (Stage 2, Job 2 of the multi-stage MapReduce)

Reads the output of Job 1 (revenue by pickup zone), which has the format:
<location>\t<trip_count>\t<total_fare>\t<total_tip>\t<total_revenue>\t<avg_fare>\t<avg_distance>

Since we need a GLOBAL top 10 (across ALL zones, not per-key), every record
is emitted under the SAME constant key "ALL". This forces every record to
be sent to a single Reducer, where they can be sorted together to find
the true top 10 by revenue.
"""
import sys

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    # Pass the whole Job-1 output line through, tagged with a constant key
    print(f"ALL\t{line}")
