
import sys
import csv

for line in sys.stdin:
    try:
        row = next(csv.reader([line]))

        if row[0] == "transaction_id":
            continue

        season = row[9]
        quantity = int(row[6])
        unit_price = float(row[7])

        revenue = quantity * unit_price

        print(f"{season}\t{quantity}\t{revenue}")

    except (ValueError, IndexError, StopIteration):
        continue
