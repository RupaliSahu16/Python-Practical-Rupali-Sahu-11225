
import pandas as pd
import numpy as np

data = {
    "Order_ID": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115],
    "Date": ["01-12-2026", "02-12-2026", "03-12-2026", "04-12-2026", "05-12-2026",
             "06-12-2026", "07-12-2026", "08-12-2026", "09-12-2026", "10-12-2026",
             "11-12-2026", "12-12-2026", "13-12-2026", "14-12-2026", "15-12-2026"],
    "Region": ["North", "South", "East", "West", "North", "South", "East", "West",
               "North", "South", "East", "West", "North", "South", "East"],
    "Category": ["Food", "Clothes", "Electronics", "Food", "Clothes", "Food",
                 "Electronics", "Clothes", "Food", "Electronics", "Food",
                 "Clothes", "Electronics", "Food", "Clothes"],
    "Product": ["Rice", "Shirt", "Phone", "Milk", "Jeans", "Bread", "Laptop",
                "Shoes", "Oil", "Watch", "Sugar", "Jacket", "Tablet", "Tea", "Cap"],
    "Units_Sold": [5, 3, 2, np.nan, 4, 6, 1, 3, 5, 2, 4, 2, 3, 5, 1],
    "Unit_Price": [50, 800, 15000, 40, np.nan, 30, 40000, 1200, 100, 2000,
                   60, 2500, 18000, 200, 300]
}

df = pd.DataFrame(data)

df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)

print("===== ORIGINAL SALES DATA =====")
print(df)

print("\nRemoving duplicate records...")
df = df.drop_duplicates()

df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])

units = df["Units_Sold"]
price = df["Unit_Price"]

df["Total_Sales"] = units * price

print("\n===== CLEANED SALES DATA =====")
print(df)

print("\nTotal Sales Above 1000:")
print(df.loc[df["Total_Sales"] > 1000])

print("\nFirst Five Records:")
print(df.iloc[:5])

print("\n===== REGION-WISE SUMMARY =====")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\n===== CATEGORY-WISE SUMMARY =====")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))

print("\n===== SALES DESCRIPTION =====")
print(df["Total_Sales"].describe())

print("\nSales report ready! Numbers sorted, duplicates gone. hehe.")
