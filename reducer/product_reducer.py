
import sys

current_product = None
product_name = None
total_quantity = 0

for line in sys.stdin:
    line = line.strip()

    if not line:
        continue

    try:
        product_id, name, quantity = line.split("\t")
        quantity = int(quantity)

        if current_product == product_id:
            total_quantity += quantity
        else:
            if current_product is not None:
                print(f"{current_product}\t{product_name}\t{total_quantity}")

            current_product = product_id
            product_name = name
            total_quantity = quantity

    except ValueError:
        continue

if current_product is not None:
    print(f"{current_product}\t{product_name}\t{total_quantity}")
