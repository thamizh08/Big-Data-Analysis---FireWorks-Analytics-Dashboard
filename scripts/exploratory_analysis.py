
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load dataset
df = pd.read_csv("data/fireworks_sales.csv")

# Calculate revenue
df["revenue"] = df["quantity"] * df["unit_price"]

# Create output folder
output = Path("output")
output.mkdir(exist_ok=True)

# Convert timestamp
df["timestamp"] = pd.to_datetime(df["timestamp"])
df["date"] = df["timestamp"].dt.date

# 1. Category-wise revenue
category_revenue = (
    df.groupby("category")["revenue"]
    .sum()
    .sort_values(ascending=False)
)

plt.figure(figsize=(10, 6))
category_revenue.plot(kind="bar")
plt.title("Category-wise Fireworks Revenue")
plt.xlabel("Category")
plt.ylabel("Revenue (Rs.)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.savefig(output / "category_revenue.png")
plt.close()

# 2. Seasonal revenue
season_order = ["Normal", "Pre-Festival", "Festival"]

season_revenue = (
    df.groupby("season")["revenue"]
    .sum()
    .reindex(season_order)
)

plt.figure(figsize=(8, 5))
season_revenue.plot(kind="bar")
plt.title("Season-wise Fireworks Revenue")
plt.xlabel("Season")
plt.ylabel("Revenue (Rs.)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(output / "seasonal_revenue.png")
plt.close()

# 3. Top 10 products
top_products = (
    df.groupby("product_name")["quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

plt.figure(figsize=(11, 6))
top_products.sort_values().plot(kind="barh")
plt.title("Top 10 Best-Selling Fireworks Products")
plt.xlabel("Total Quantity Sold")
plt.ylabel("Product")
plt.tight_layout()
plt.savefig(output / "top_products.png")
plt.close()

# 4. Daily revenue
daily_revenue = (
    df.groupby("date")["revenue"]
    .sum()
    .sort_index()
)

plt.figure(figsize=(12, 6))
daily_revenue.plot(kind="line", marker=".")
plt.title("Daily Fireworks Revenue Trend")
plt.xlabel("Date")
plt.ylabel("Revenue (Rs.)")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()
plt.savefig(output / "daily_revenue.png")
plt.close()

print("EDA completed successfully!")
print("\nTotal Revenue: Rs.", f"{df['revenue'].sum():,.2f}")

print("\nCategory Revenue:")
print(category_revenue)

print("\nSeason Revenue:")
print(season_revenue)

print("\nTop 10 Products:")
print(top_products)

print("\nCharts saved in the output folder.")
