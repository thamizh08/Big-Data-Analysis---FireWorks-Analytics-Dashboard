
import sys
import csv

for line in sys.stdin:
    try:
        row = next(csv.reader([line]))

        # Skip CSV header
        if row[0] == "transaction_id":
            continue

        category = row[5]
        quantity = int(row[6])
        unit_price = float(row[7])

        revenue = quantity * unit_price

        # Emit category and revenue
        print(f"{category}\t{revenue}")

    except (ValueError, IndexError, StopIteration):
        continue
