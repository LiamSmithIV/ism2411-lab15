# ISM2411 Lab 15 — Aggregate & Chart — Capstone Warm-up
# Name: Liam Smith
#
# Reflection 1:
# Yes, mostly. Each chart has a clear title and labeled axes, so the key finding shows up quickly.
# The category chart's labels are tilted to fit, so a horizontal bar chart might read faster there.
#
# Reflection 2:
# South drove $596,255.96 in revenue, about $106,000 more than West, the second-highest region.
# December was the peak month at $199,684.11, about 26.5% above the monthly average of $157,883.43.
# The median order was $144.00 while the mean was $409.20, so a few large orders skew the average up.
#
# Reflection 3:
# Getting Git connected was the hardest part, since the folder was created before the repo was
# cloned. For the capstone, I'll clone the repo first and then add my files.

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")

# ── EXERCISE 1: REVENUE BY REGION ─────────────────────────────
region_revenue = df.groupby("region")["revenue"].sum().reset_index()
region_revenue = region_revenue.sort_values("revenue", ascending=False)
print(region_revenue)

plt.bar(region_revenue["region"], region_revenue["revenue"], color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

# Finding: South is the top region with $596,255.96 in revenue, about $106,000 more than West in second place.

# ── EXERCISE 2: MONTHLY REVENUE TREND ─────────────────────────
df["order_date"] = pd.to_datetime(df["order_date"])
df["month"] = df["order_date"].dt.month
monthly_revenue = df.groupby("month")["revenue"].sum().reset_index()
print(monthly_revenue)
print("Average month:", monthly_revenue["revenue"].mean())

plt.plot(monthly_revenue["month"], monthly_revenue["revenue"], marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.savefig("charts/q2_monthly_trend.png")
plt.show()

# Finding: December is the peak month with $199,684.11 in revenue, about 26.5% above the monthly average of $157,883.43.

# ── EXERCISE 3: ORDER SIZE DISTRIBUTION ───────────────────────
plt.hist(df["revenue"], bins=20, color="darkorange")
plt.title("Distribution of Order Size")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.savefig("charts/q3_order_distribution.png")
plt.show()

print("Median:", df["revenue"].median())
print("Mean:", df["revenue"].mean())

# Finding: the distribution is right-skewed, with a median order of $144.00 and a mean of $409.20;
# a few very large orders pull the mean up, so an analyst should use the median to describe a typical order.

# ── EXERCISE 4: CUSTOM QUESTION ───────────────────────────────
# Question: Which product categories bring in the most revenue?
# Chart choice: a bar chart is the clearest way to compare revenue totals across categories.
category_revenue = df.groupby("product_category")["revenue"].sum().reset_index()
category_revenue = category_revenue.sort_values("revenue", ascending=False)
print(category_revenue)

plt.bar(category_revenue["product_category"], category_revenue["revenue"], color="slateblue")
plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()

# Finding: Electronics is the top category with $617,205.97 in revenue, about 33% of all sales,
# and together with Furniture it makes up more than half of total revenue.

# ── EXERCISE 5: SEABORN VERSION ───────────────────────────────
sns.barplot(data=region_revenue, x="region", y="revenue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

# Difference noticed: the Seaborn version needed less code to style the bars, since sns.barplot
# reads the column names straight from the DataFrame and gives each bar its own color by default.

# ── EXERCISE 6: MULTIPLE AGGREGATIONS ─────────────────────────
summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
).reset_index()
summary["avg_order_value"] = summary["total_revenue"] / summary["order_count"]
print(summary)

# Most orders: South, with 1,439 orders.
# Highest average order value: North, at $452.25 per order, even though South has the most orders and revenue.