
import sys
import csv

for line in sys.stdin:
    try:
        row = next(csv.reader([line]))

        # Skip header
        if row[0] == "transaction_id":
            continue

        area = row[2]
        quantity = int(row[6])
        unit_price = float(row[7])

        revenue = quantity * unit_price

        # Emit area, quantity and revenue
        print(f"{area}\t{quantity}\t{revenue}")

    except (ValueError, IndexError, StopIteration):
        continue
