# ISM2411 Lab 15: Aggregate & Chart
# Run from inside the ism2411-lab15 folder:  python3 aggregate.py

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])


# ==================================================
# Q1: Which region brings in the most revenue?
# ==================================================
q1 = df.groupby("region")["revenue"].sum().reset_index()
q1 = q1.sort_values("revenue", ascending=False)

# Exercise 5 (Seaborn version)
# Difference: sns.barplot takes the DataFrame and column names directly,
# while plt.bar needs the x values and heights passed in separately.
plt.figure(figsize=(8, 5))
sns.barplot(data=q1, x="region", y="revenue", color="steelblue")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

top = q1.iloc[0]
pct = (top["revenue"] / q1["revenue"].mean() - 1) * 100
print(f"Q1: {top['region']} drove ${top['revenue']:,.2f} in revenue, "
      f"{pct:.1f}% above the regional average.")
# Q1 answer: South is the top region with $577,070.57 in revenue.


# ==================================================
# Q2: How does revenue change month to month?
# ==================================================
df["month"] = df["order_date"].dt.month
q2 = df.groupby("month")["revenue"].sum().reindex(range(1, 13))

plt.figure(figsize=(9, 5))
plt.plot(q2.index, q2.values, marker="o")
plt.xticks(range(1, 13))
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.close()

peak = q2.idxmax()
pct = (q2.max() / q2.mean() - 1) * 100
print(f"Q2: Month {peak} peaked at ${q2.max():,.2f}, "
      f"{pct:.1f}% above the monthly average.")
# Q2 answer: December is the peak month at $195,214.59, 30.3% above the monthly average.


# ==================================================
# Q3: How big is a typical order?
# ==================================================
plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="seagreen", edgecolor="black")
plt.title("Distribution of Order Size")
plt.xlabel("Order revenue ($)")
plt.ylabel("Number of orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()

mean = df["revenue"].mean()
median = df["revenue"].median()
print(f"Q3: median order ${median:,.2f}, mean order ${mean:,.2f}")
# Q3 answer: Right-skewed (mean $388.70, median $143.00). A few large orders pull the
# mean up, so an analyst should use the median to describe a typical order.


# ==================================================
# Q4: Which day of the week earns the most revenue?
# (useful for planning staffing and promotions)
# ==================================================
# Chart type: a bar chart, because weekdays are separate categories
# being compared to each other.
days = ["Monday", "Tuesday", "Wednesday", "Thursday",
        "Friday", "Saturday", "Sunday"]
df["weekday"] = df["order_date"].dt.day_name()
q4 = df.groupby("weekday")["revenue"].sum().reindex(days, fill_value=0)

plt.figure(figsize=(9, 5))
plt.bar(q4.index, q4.values, color="darkorange")
plt.title("Total Revenue by Day of Week")
plt.xlabel("Day of week")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

print(f"Q4: {q4.idxmax()} earns the most, ${q4.max():,.2f}")


# ==================================================
# Exercise 6: Orders and revenue per region
# ==================================================
summary = df.groupby("region")["revenue"].agg(
    total_revenue="sum", order_count="count"
)
summary["avg_order_value"] = summary["total_revenue"] / summary["order_count"]
print(summary)
print("Most orders:", summary["order_count"].idxmax())
print("Highest average order value:", summary["avg_order_value"].idxmax())
# Answer: South has the most orders (1,465). North has the highest average order value ($423.57).




