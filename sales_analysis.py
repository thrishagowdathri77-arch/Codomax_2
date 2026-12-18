# CodeAlpha Week 2
# Sales Data Analysis Using Python

import pandas as pd
import matplotlib.pyplot as plt

print("=" * 50)
print("         SALES DATA ANALYSIS")
print("=" * 50)

# Step 1: Load sales dataset
try:
    df = pd.read_csv("sales_data.csv")
except FileNotFoundError:
    print("Error: sales_data.csv file not found!")
    raise SystemExit

# Step 2: Display original data
print("\nOriginal Sales Data:")
print(df)

# Step 3: Clean the data
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")
df["Unit_Price"] = pd.to_numeric(df["Unit_Price"], errors="coerce")

df = df.dropna(subset=["Date"])

df["Product"] = df["Product"].fillna("Unknown")
df["City"] = df["City"].fillna("Unknown")

df["Quantity"] = df["Quantity"].fillna(
    df["Quantity"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Step 4: Calculate total sales
df["Sales"] = df["Quantity"] * df["Unit_Price"]

print("\nCleaned Sales Data:")
print(df.to_string(index=False))

# Step 5: Monthly sales analysis
df["Month"] = df["Date"].dt.to_period("M").astype(str)

monthly_sales = df.groupby("Month")["Sales"].sum()

print("\nMonthly Sales:")
print(monthly_sales)

# Step 6: Top-selling products
product_sales = df.groupby("Product")["Quantity"].sum()

top_products = product_sales.sort_values(ascending=False)

print("\nTop-Selling Products:")
print(top_products)

# Step 7: Sales by city
city_sales = df.groupby("City")["Sales"].sum()

print("\nSales by City:")
print(city_sales.sort_values(ascending=False))

# Step 8: Total sales report
print("\n" + "=" * 50)
print("             FINAL SALES REPORT")
print("=" * 50)

print("Total Revenue: Rs.", round(df["Sales"].sum(), 2))
print("Total Products Sold:", int(df["Quantity"].sum()))
print("Number of Cities:", df["City"].nunique())
print("Number of Products:", df["Product"].nunique())

# Step 9: Monthly sales chart
monthly_sales.plot(kind="bar", figsize=(8, 5))

plt.title("Monthly Sales Analysis")
plt.xlabel("Month")
plt.ylabel("Sales (Rs.)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("monthly_sales.png")
plt.show()

# Step 10: Top products chart
top_products.plot(kind="bar", figsize=(8, 5))

plt.title("Top-Selling Products")
plt.xlabel("Product")
plt.ylabel("Quantity Sold")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("top_products.png")
plt.show()

# Step 11: City sales chart
city_sales.sort_values(ascending=False).plot(
    kind="bar", figsize=(8, 5)
)

plt.title("Sales by City")
plt.xlabel("City")
plt.ylabel("Sales (Rs.)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("city_sales.png")
plt.show()

print("\nAll charts generated successfully!")
print("Sales analysis completed successfully!")