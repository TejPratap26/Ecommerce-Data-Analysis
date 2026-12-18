from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "ecommerce_sales.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA)
df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
df = df.dropna(subset=["order_date", "customer_id", "revenue"])
df["month"] = df["order_date"].dt.to_period("M").astype(str)

print("DATASET OVERVIEW")
print(df.head())
print(f"\nRows: {len(df)} | Customers: {df['customer_id'].nunique()}")

summary = pd.DataFrame({
    "Metric": ["Total Revenue", "Total Orders", "Unique Customers", "Units Sold", "Average Order Value"],
    "Value": [
        df["revenue"].sum(),
        df["order_id"].nunique(),
        df["customer_id"].nunique(),
        df["quantity"].sum(),
        df.groupby("order_id")["revenue"].sum().mean()
    ]
})
summary.to_csv(OUT / "kpi_summary.csv", index=False)

monthly = df.groupby("month", as_index=False)["revenue"].sum()
monthly.to_csv(OUT / "monthly_revenue.csv", index=False)

category = df.groupby("category", as_index=False).agg(
    revenue=("revenue", "sum"),
    orders=("order_id", "nunique"),
    units_sold=("quantity", "sum")
).sort_values("revenue", ascending=False)
category.to_csv(OUT / "category_performance.csv", index=False)

top_products = df.groupby("product", as_index=False)["revenue"].sum().sort_values("revenue", ascending=False).head(10)
top_products.to_csv(OUT / "top_products.csv", index=False)

customer = df.groupby("customer_id", as_index=False).agg(
    total_spend=("revenue", "sum"),
    orders=("order_id", "nunique")
).sort_values("total_spend", ascending=False)
customer.to_csv(OUT / "customer_analysis.csv", index=False)

plt.figure(figsize=(10, 5))
plt.plot(monthly["month"], monthly["revenue"], marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(OUT / "monthly_revenue.png", dpi=150)
plt.close()

plt.figure(figsize=(8, 5))
plt.bar(category["category"], category["revenue"])
plt.title("Revenue by Product Category")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.xticks(rotation=25)
plt.tight_layout()
plt.savefig(OUT / "category_revenue.png", dpi=150)
plt.close()

print("\nKPI SUMMARY")
print(summary.to_string(index=False))
print("\nCategory performance saved to outputs/category_performance.csv")
print("Charts and CSV reports saved in outputs/")
