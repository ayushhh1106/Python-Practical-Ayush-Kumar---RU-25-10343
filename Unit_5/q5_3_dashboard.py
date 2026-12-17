# Name: <Ayush kumar> | Roll No: <RU-25-10343> | Unit: 5 | Question: 5.3
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
revenue = np.array([120, 135, 150, 145, 160, 175, 170, 185, 190, 200, 215, 240])
expenses = np.array([90, 95, 105, 110, 115, 120, 125, 130, 135, 140, 150, 160])
profit = revenue - expenses
ad_spend = np.array([10, 12, 14, 13, 16, 18, 17, 20, 21, 23, 25, 30])
categories = ["Electronics", "Clothing", "Home", "Books", "Toys"]
cat_sales = [420, 310, 275, 150, 190]
orders = np.random.default_rng(3).normal(500, 120, 300)

fig, axes = plt.subplots(2, 2, figsize=(13, 9))
fig.suptitle("Executive Business Dashboard 2026", fontsize=16, fontweight="bold")

axes[0, 0].plot(months, revenue, marker="o", color="tab:blue", label="Revenue")
axes[0, 0].plot(months, expenses, marker="s", color="tab:red", label="Expenses")
axes[0, 0].set(title="Monthly Revenue vs Expenses", ylabel="Amount (in thousands)")
axes[0, 0].legend(); axes[0, 0].grid(alpha=0.3)

axes[0, 1].scatter(ad_spend, profit, color="tab:green", s=60, label="Months")
axes[0, 1].set(title="Ad Spend vs Profit", xlabel="Ad spend (k)", ylabel="Profit (k)")
axes[0, 1].legend(); axes[0, 1].grid(alpha=0.3)

axes[1, 0].bar(categories, cat_sales, color="tab:purple", label="Sales")
axes[1, 0].set(title="Category-wise Sales", ylabel="Sales (k)")
axes[1, 0].legend(); axes[1, 0].grid(axis="y", alpha=0.3)

axes[1, 1].hist(orders, bins=15, color="tab:orange", edgecolor="black", label="Orders")
axes[1, 1].set(title="Order Value Distribution", xlabel="Order value", ylabel="Count")
axes[1, 1].legend(); axes[1, 1].grid(alpha=0.3)

plt.tight_layout()
plt.savefig("dashboard.png", dpi=200)
print("Saved dashboard.png")
