
import pandas as pd
import matplotlib.pyplot as plt
import json
import os

# Project paths
BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "output", "hadoop_results")
CHARTS = os.path.join(BASE, "output", "dashboard_assets")

os.makedirs(CHARTS, exist_ok=True)

# 1. Read Hadoop outputs
category = pd.read_csv(
    os.path.join(DATA, "category_revenue.tsv"),
    sep="\t", header=None,
    names=["Category", "Revenue"]
)

area = pd.read_csv(
    os.path.join(DATA, "area_sales.tsv"),
    sep="\t", header=None,
    names=["Area", "Quantity", "Revenue"]
)

season = pd.read_csv(
    os.path.join(DATA, "season_sales.tsv"),
    sep="\t", header=None,
    names=["Season", "Quantity", "Revenue"]
)

product = pd.read_csv(
    os.path.join(DATA, "product_sales.tsv"),
    sep="\t", header=None,
    names=["ProductID", "Product", "Quantity"]
)

# 2. Clean numeric columns
for df in [category]:
    df["Revenue"] = pd.to_numeric(df["Revenue"], errors="coerce")

for df in [area, season]:
    df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
    df["Revenue"] = pd.to_numeric(df["Revenue"], errors="coerce")

product["Quantity"] = pd.to_numeric(
    product["Quantity"], errors="coerce"
)

category.dropna(inplace=True)
area.dropna(inplace=True)
season.dropna(inplace=True)
product.dropna(inplace=True)

# 3. Calculate KPIs
total_revenue = float(category["Revenue"].sum())
total_quantity = int(area["Quantity"].sum())
total_areas = int(area["Area"].nunique())
total_categories = int(category["Category"].nunique())

top_product = product.sort_values(
    "Quantity", ascending=False
).iloc[0]

# 4. Generate category revenue chart
plt.figure(figsize=(9, 5))
plt.bar(category["Category"], category["Revenue"])
plt.title("Revenue by Fireworks Category")
plt.xlabel("Category")
plt.ylabel("Revenue (INR)")
plt.xticks(rotation=25)
plt.tight_layout()
plt.savefig(os.path.join(CHARTS, "category_revenue.png"))
plt.close()

# 5. Generate area sales chart
plt.figure(figsize=(9, 5))
plt.bar(area["Area"], area["Revenue"])
plt.title("Revenue by Sales Area")
plt.xlabel("Area")
plt.ylabel("Revenue (INR)")
plt.xticks(rotation=25)
plt.tight_layout()
plt.savefig(os.path.join(CHARTS, "area_revenue.png"))
plt.close()

# 6. Generate seasonal revenue chart
season_order = ["Normal Days", "Pre-Festival Days", "Festival Days"]
season["Season"] = pd.Categorical(
    season["Season"],
    categories=season_order,
    ordered=True
)
season = season.sort_values("Season")

plt.figure(figsize=(8, 5))
plt.bar(season["Season"].astype(str), season["Revenue"])
plt.title("Seasonal Revenue Analysis")
plt.xlabel("Season")
plt.ylabel("Revenue (INR)")
plt.tight_layout()
plt.savefig(os.path.join(CHARTS, "seasonal_revenue.png"))
plt.close()

# 7. Generate top 10 products chart
top10 = product.sort_values(
    "Quantity", ascending=False
).head(10)

plt.figure(figsize=(10, 6))
plt.barh(top10["Product"], top10["Quantity"])
plt.title("Top 10 Best-Selling Fireworks Products")
plt.xlabel("Total Quantity Sold")
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig(os.path.join(CHARTS, "top_products.png"))
plt.close()

# 8. Save combined KPI summary
summary = {
    "total_revenue": total_revenue,
    "total_quantity_sold": total_quantity,
    "total_areas": total_areas,
    "total_categories": total_categories,
    "best_selling_product": str(top_product["Product"]),
    "best_selling_quantity": int(top_product["Quantity"])
}

with open(os.path.join(CHARTS, "summary.json"), "w") as file:
    json.dump(summary, file, indent=4)

# 9. Display summary
print("\n===== SIVAKASI FIREWORKS ANALYTICS =====")
print(f"Total Revenue       : Rs. {total_revenue:,.2f}")
print(f"Total Quantity Sold : {total_quantity:,}")
print(f"Areas Analysed      : {total_areas}")
print(f"Categories Analysed : {total_categories}")
print(f"Best-Selling Product: {top_product['Product']}")
print(f"Quantity Sold       : {int(top_product['Quantity']):,}")

print("\nDashboard charts saved in:", CHARTS)
print("Integration completed successfully!")
