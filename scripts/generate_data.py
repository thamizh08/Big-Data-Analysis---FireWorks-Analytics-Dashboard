
import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

random.seed(42)

RECORDS = 100_000

areas = [
    "Sivakasi",
    "Sattur",
    "Virudhunagar",
    "Srivilliputhur",
    "Nearby Areas"
]

products = [
    ("P001", "Electric Sparklers", "Sparklers", 100),
    ("P002", "Colour Sparklers", "Sparklers", 150),
    ("P003", "Gold Sparklers", "Sparklers", 200),
    ("P004", "Deluxe Sparklers", "Sparklers", 250),
    ("P005", "Small Flower Pot", "Flower Pots", 120),
    ("P006", "Big Flower Pot", "Flower Pots", 250),
    ("P007", "Special Flower Pot", "Flower Pots", 350),
    ("P008", "Deluxe Flower Pot", "Flower Pots", 500),
    ("P009", "Small Ground Chakkar", "Ground Chakkars", 100),
    ("P010", "Big Ground Chakkar", "Ground Chakkars", 200),
    ("P011", "Colour Chakkar", "Ground Chakkars", 250),
    ("P012", "Deluxe Chakkar", "Ground Chakkars", 400),
    ("P013", "Small Rocket", "Rockets", 150),
    ("P014", "Whistling Rocket", "Rockets", 250),
    ("P015", "Sky Rocket", "Rockets", 350),
    ("P016", "Deluxe Rocket", "Rockets", 500),
    ("P017", "Family Gift Box", "Gift Boxes", 800),
    ("P018", "Premium Gift Box", "Gift Boxes", 1200),
    ("P019", "Grand Gift Box", "Gift Boxes", 1800),
    ("P020", "Deluxe Gift Box", "Gift Boxes", 2500)
]

shops = [
    f"SHOP{i:03d}"
    for i in range(1, 51)
]

start_date = datetime(2026, 8, 1)

output_path = Path("data/fireworks_sales.csv")
output_path.parent.mkdir(exist_ok=True)

with output_path.open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow([
        "transaction_id",
        "shop_id",
        "shop_area",
        "product_id",
        "product_name",
        "category",
        "quantity",
        "unit_price",
        "timestamp",
        "season"
    ])

    for i in range(1, RECORDS + 1):

        day = random.choices(
            [
                random.randint(0, 59),
                random.randint(60, 79),
                random.randint(80, 89)
            ],
            weights=[60, 25, 15]
        )[0]

        if day < 60:
            season = "Normal"
        elif day < 80:
            season = "Pre-Festival"
        else:
            season = "Festival"

        shop_id = random.choice(shops)
        area = areas[(int(shop_id[4:]) - 1) // 10]

        product_id, product_name, category, price = random.choice(products)

        quantity = random.randint(1, 20)

        timestamp = start_date + timedelta(
            days=day,
            hours=random.randint(9, 21),
            minutes=random.randint(0, 59)
        )

        writer.writerow([
            f"T{i:06d}",
            shop_id,
            area,
            product_id,
            product_name,
            category,
            quantity,
            price,
            timestamp.strftime("%Y-%m-%d %H:%M:%S"),
            season
        ])

print(f"Dataset generated successfully: {RECORDS} records")
print(f"Saved to: {output_path}")
