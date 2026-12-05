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