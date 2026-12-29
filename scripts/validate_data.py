
import pandas as pd
from pathlib import Path

file_path = Path("data/fireworks_sales.csv")

if not file_path.exists():
    raise FileNotFoundError("Dataset not found. Run generate_data.py first.")

df = pd.read_csv(file_path)

print("\n========== DATASET VALIDATION ==========")

# 1. Dataset dimensions
print("\n1. Dataset Shape:")
print(df.shape)

# 2. Missing values
print("\n2. Missing Values:")
print(df.isnull().sum())

# 3. Duplicate records
print("\n3. Duplicate Rows:")
print(df.duplicated().sum())

# 4. Duplicate transaction IDs
print("\n4. Duplicate Transaction IDs:")
print(df["transaction_id"].duplicated().sum())

# 5. Invalid quantities
print("\n5. Invalid Quantities:")
print((df["quantity"] <= 0).sum())

# 6. Invalid prices
print("\n6. Invalid Prices:")
print((df["unit_price"] <= 0).sum())

# 7. Invalid seasons
valid_seasons = ["Normal", "Pre-Festival", "Festival"]
print("\n7. Invalid Seasons:")
print((~df["season"].isin(valid_seasons)).sum())

# 8. Unique shops and products
print("\n8. Unique Shops:", df["shop_id"].nunique())
print("Unique Products:", df["product_id"].nunique())
print("Unique Areas:", df["shop_area"].nunique())

# 9. Sales revenue
df["revenue"] = df["quantity"] * df["unit_price"]

print("\n9. Total Revenue:")
print(f"Rs. {df['revenue'].sum():,.2f}")

# 10. Season-wise records
print("\n10. Season Distribution:")
print(df["season"].value_counts())

# 11. Final status
valid = (
    len(df) == 100000
    and not df.isnull().any().any()
    and not df.duplicated().any()
    and (df["quantity"] > 0).all()
    and (df["unit_price"] > 0).all()
    and df["season"].isin(valid_seasons).all()
    and df["shop_id"].nunique() == 50
    and df["product_id"].nunique() == 20
    and df["shop_area"].nunique() == 5
)

print("\n========== FINAL RESULT ==========")

if valid:
    print("SUCCESS: Dataset passed basic validation.")
else:
    print("FAILED: Dataset contains validation issues.")
