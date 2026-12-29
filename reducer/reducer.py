
import sys

current_category = None
total_revenue = 0.0

for line in sys.stdin:
    line = line.strip()

    if not line:
        continue

    try:
        category, revenue = line.split("\t", 1)
        revenue = float(revenue)

        if current_category == category:
            total_revenue += revenue

        else:
            if current_category is not None:
                print(f"{current_category}\t{total_revenue:.2f}")

            current_category = category
            total_revenue = revenue

    except ValueError:
        continue

# Print final category
if current_category is not None:
    print(f"{current_category}\t{total_revenue:.2f}")
