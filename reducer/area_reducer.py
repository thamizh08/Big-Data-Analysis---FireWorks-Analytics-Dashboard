
import sys

current_area = None
total_quantity = 0
total_revenue = 0.0

for line in sys.stdin:
    line = line.strip()

    if not line:
        continue

    try:
        area, quantity, revenue = line.split("\t")

        quantity = int(quantity)
        revenue = float(revenue)

        if current_area == area:
            total_quantity += quantity
            total_revenue += revenue

        else:
            if current_area is not None:
                print(
                    f"{current_area}\t"
                    f"{total_quantity}\t"
                    f"{total_revenue:.2f}"
                )

            current_area = area
            total_quantity = quantity
            total_revenue = revenue

    except ValueError:
        continue

if current_area is not None:
    print(
        f"{current_area}\t"
        f"{total_quantity}\t"
        f"{total_revenue:.2f}"
    )
