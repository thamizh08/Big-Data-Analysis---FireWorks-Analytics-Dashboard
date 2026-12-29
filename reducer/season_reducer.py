
import sys

current_season = None
total_quantity = 0
total_revenue = 0.0

for line in sys.stdin:
    line = line.strip()

    if not line:
        continue

    try:
        season, quantity, revenue = line.split("\t")

        quantity = int(quantity)
        revenue = float(revenue)

        if current_season == season:
            total_quantity += quantity
            total_revenue += revenue

        else:
            if current_season is not None:
                print(
                    f"{current_season}\t"
                    f"{total_quantity}\t"
                    f"{total_revenue:.2f}"
                )

            current_season = season
            total_quantity = quantity
            total_revenue = revenue

    except ValueError:
        continue

if current_season is not None:
    print(
        f"{current_season}\t"
        f"{total_quantity}\t"
        f"{total_revenue:.2f}"
    )
