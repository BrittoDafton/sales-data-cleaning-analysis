import pandas as pd

df=pd.read_excel('clean_sales_data.xlsx')
region_profit=df.groupby("Region")["Total Profit"].sum().sort_values(ascending=False)
print(region_profit)

product_profit=df.groupby("Product Description")["Total Profit"].sum().sort_values(ascending=False)
print(product_profit)
units_sold=df.groupby("Product Description")["Units Sold"].sum().sort_values(ascending=False)
print(units_sold)

df["Month"] = df["Order Date"].dt.month
month_profit = df.groupby("Month")["Total Profit"].sum().sort_values(ascending=False)
print(month_profit)

discount_profit = df.groupby("Discount")["Total Profit"].sum().sort_values(ascending=False)
print(discount_profit)

channel_profit = df.groupby("Sales Channel")["Total Profit"].agg(["sum", "mean", "count"])
print(channel_profit)