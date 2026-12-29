
import sys
import csv

for line in sys.stdin:
    try:
        row = next(csv.reader([line]))

        if row[0] == "transaction_id":
            continue

        product_id = row[3]
        product_name = row[4]
        quantity = int(row[6])

        print(f"{product_id}\t{product_name}\t{quantity}")

    except (ValueError, IndexError, StopIteration):
        continue

