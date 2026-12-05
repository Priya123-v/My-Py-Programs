
import pandas as pd
import matplotlib

matplotlib.use("TkAgg")
import matplotlib.pyplot as plt

# Create sample retail sales dataset
data = {
    "Date": [
        "2026-01-05", "2026-01-15", "2026-02-10",
        "2026-02-20", "2026-03-05", "2026-03-18",
        "2026-04-08", "2026-04-22"
    ],
    "Category": [
        "Electronics", "Clothing", "Electronics", "Food",
        "Clothing", "Food", "Electronics", "Clothing"
    ],
    "Units_Sold": [10, 20, 15, 25, 18, 30, 12, 22],
    "Unit_Price": [2000, 500, 2500, 100, 700, 120, 3000, 600],
    "Region": [
        "North", "South", "East", "West",
        "North", "South", "East", "West"
    ]
}

# Create CSV file
pd.DataFrame(data).to_csv("experiment_9_retail_sales.csv", index=False)

# Read dataset
df = pd.read_csv("experiment_9_retail_sales.csv")

# Convert Date column
df["Date"] = pd.to_datetime(df["Date"])

# Calculate revenue
df["Revenue"] = df["Units_Sold"] * df["Unit_Price"]

print("----- RETAIL SALES DATASET -----")
print(df.head())

# Total sales analysis
print("\nTotal Units Sold:", df["Units_Sold"].sum())
print("Total Revenue: Rs.", df["Revenue"].sum())

# Monthly revenue analysis
monthly_sales = df.groupby(
    df["Date"].dt.to_period("M")
)["Revenue"].sum()

print("\n----- MONTHLY REVENUE -----")
print(monthly_sales)

# Category-wise revenue
category_sales = df.groupby("Category")["Revenue"].sum()

print("\n----- CATEGORY-WISE REVENUE -----")
print(category_sales)

# Region-wise revenue
region_sales = df.groupby("Region")["Revenue"].sum()

print("\n----- REGION-WISE REVENUE -----")
print(region_sales)

# Visualization 1: Monthly Revenue
plt.figure(figsize=(9, 5))

monthly_sales.index = monthly_sales.index.astype(str)

plt.plot(
    monthly_sales.index,
    monthly_sales.values,
    marker="o",
    linewidth=2,
    label="Monthly Revenue"
)

plt.title("Monthly Retail Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue (Rs.)")
plt.legend()
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()

# Visualization 2: Category-wise Bar Chart
plt.figure(figsize=(8, 5))

category_sales.plot(
    kind="bar",
    color="lightgreen",
    edgecolor="black"
)

plt.title("Category-wise Revenue Comparison")
plt.xlabel("Product Category")
plt.ylabel("Revenue (Rs.)")
plt.xticks(rotation=0)
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()

# Visualization 3: Region-wise Pie Chart
plt.figure(figsize=(7, 7))

plt.pie(
    region_sales,
    labels=region_sales.index,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Region-wise Revenue Distribution")
plt.tight_layout()
plt.show()

# Visualization 4: Units Sold vs Revenue
plt.figure(figsize=(8, 5))

plt.scatter(
    df["Units_Sold"],
    df["Revenue"],
    color="red",
    marker="o"
)

plt.title("Units Sold vs Revenue")
plt.xlabel("Units Sold")
plt.ylabel("Revenue (Rs.)")
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()

print("\nData Visualization Completed Successfully!")
