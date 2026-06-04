# import pandas as pd

# df = pd.read_csv("data/Global_Superstore2.csv", encoding="latin1")

# print("\nFirst 5 Rows:")
# print(df.head())

# print("\nDataset Shape:")
# print(df.shape)

# print("\nColumn Names:")
# print(df.columns)

# print("\nDataset Information:")
# print(df.info())

# print("\nStatistical Summary:")
# print(df.describe())
import pandas as pd

df = pd.read_csv("data/Global_Superstore2.csv", encoding="latin1")

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True)

df["Ship Date"] = pd.to_datetime(df["Ship Date"], dayfirst=True)

print("\nDate Conversion Successful!")

print(df[["Order Date", "Ship Date"]].head())

import matplotlib.pyplot as plt

df["Month"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby("Month")["Sales"].sum()

print("\nMonthly Sales:")
print(monthly_sales)

monthly_sales.plot(figsize=(12,6))

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig("graphs/monthly_sales_trend.png")

plt.show()

category_sales = df.groupby("Category")["Sales"].sum()

print("\nCategory Wise Sales:")
print(category_sales)

category_sales.plot(
    kind="bar",
    figsize=(8,5)
)

plt.title("Category Wise Sales")
plt.xlabel("Category")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig("graphs/category_sales.png")

plt.show()

region_sales = df.groupby("Region")["Sales"].sum().sort_values(ascending=False)

print("\nRegion Wise Sales:")
print(region_sales)

region_sales.plot(
    kind="bar",
    figsize=(12,6)
)

plt.title("Region Wise Sales")
plt.xlabel("Region")
plt.ylabel("Total Sales")

plt.tight_layout()

plt.savefig("graphs/region_sales.png")

plt.show()

profit_by_category = df.groupby("Category")["Profit"].sum().sort_values(ascending=False)

print("\nProfit By Category:")
print(profit_by_category)

profit_by_category.plot(
    kind="bar",
    figsize=(8,5)
)

plt.title("Profit By Category")
plt.xlabel("Category")
plt.ylabel("Total Profit")

plt.tight_layout()

plt.savefig("graphs/profit_by_category.png")

plt.show()

import seaborn as sns

numeric_columns = ["Sales", "Quantity", "Discount", "Profit", "Shipping Cost"]

correlation_matrix = df[numeric_columns].corr()

print("\nCorrelation Matrix:")
print(correlation_matrix)

plt.figure(figsize=(8,6))

sns.heatmap(
    correlation_matrix,
    annot=True,
    cmap="coolwarm"
)

plt.title("Correlation Heatmap")

plt.tight_layout()

plt.savefig("graphs/correlation_heatmap.png")

plt.show()