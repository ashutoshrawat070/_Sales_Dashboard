import pandas as pd
import matplotlib.pyplot as plt


# Load data
df = pd.read_csv("sales_data.csv")


print("RAW DATA")
print(df)


# Check missing values

print("\nMissing Values")
print(df.isnull().sum())

df = df.drop_duplicates()


# Date conversion

df["Date"] = pd.to_datetime(df["Date"])


# Profit calculation

df["Profit"] = df["Sales"] - df["Cost"]


# Profit %

df["Profit_Percentage"] = (
    df["Profit"] / df["Sales"]
)*100



print("\nCLEAN DATA")
print(df)


df.to_csv(
    "cleaned_sales.csv",
    index=False
)




total_sales = df["Sales"].sum()

total_profit = df["Profit"].sum()

orders = df["Order_ID"].count()

quantity = df["Quantity"].sum()


print("\nDashboard KPIs")

print("Total Sales:", total_sales)
print("Total Profit:", total_profit)
print("Orders:", orders)
print("Quantity Sold:", quantity)


print("\nProduct Performance")

product = (
    df.groupby("Product")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print(product)


print("\nRegion Analysis")

region = (
    df.groupby("Region")["Sales"]
    .sum()
)

print(region)



product.plot(
    kind="bar",
    title="Revenue By Product"
)

plt.show()


region.plot(
    kind="bar",
    title="Revenue By Region"
)

plt.show()