#!/usr/bin/env python
"""
mapper_payment.py
Extracts payment_type along with fare and tip amounts.

NYC TLC payment_type codes:
1 = Credit card, 2 = Cash, 3 = No charge, 4 = Dispute, 5 = Unknown, 6 = Voided trip

Output: "<payment_type>\t1,<fare_amount>,<tip_amount>"
"""
import sys

for line in sys.stdin:
    line = line.strip()

    if line.startswith("VendorID"):
        continue

    fields = line.split(",")

    # 9=payment_type, 10=fare_amount, 13=tip_amount
    if len(fields) < 17:
        continue

    try:
        payment_type = fields[9]
        fare_amount = float(fields[10])
        tip_amount = float(fields[13])
        print(f"{payment_type}\t1,{fare_amount},{tip_amount}")
    except (ValueError, IndexError):
        continue
