import pandas as pd
df=pd.read_excel('messy_sales_data.xlsx')
print(df.head())
print(df.info())
df=df.drop_duplicates()
print(df.shape)
df["Sales Channel"]= df["Sales Channel"].str.strip().str.title()
df["Country"]=df["Country"].str.strip()
print(df["Country"].unique())

df["Country"]=df["Country"].str.strip().str.upper()
df["Country"]=df["Country"].replace({
    "U.S.A":"USA", "US":"USA", "UNITED STATES":"USA", "usa":"USA","United States": "USA", 
    "United Kingdom": "UK",
    "U.K.":"UK","UNITED KINGDOM":"UK","uk":"UK",
})
print(df["Country"].unique())

df["Order Date"]=pd.to_datetime(df["Order Date"], format="mixed", dayfirst=True, errors='coerce')
print(df["Order Date"].isna().sum())

df["Discount"]=df["Discount"].astype(str).str.replace("%","", regex=False)
df["Discount"]=pd.to_numeric(df["Discount"], errors='coerce')
df.loc[df["Discount"]>1, "Discount"]=df["Discount"]/100
print(df["Discount"].describe())

print(df["Units Sold"].describe())
print(df[(df["Units Sold"] < 1) | (df["Units Sold"] > 50)])

bad = (df["Units Sold"] < 1) | (df["Units Sold"] > 50)
df.loc[bad, "Units Sold"] = (df["Revenue"] / (df["Unit Price"] * (1 - df["Discount"]))).round()
print(df.loc[bad, ["Order ID", "Units Sold"]])
df.loc[bad, "Units Sold"] = None
print(df["Units Sold"].isna().sum())

df["Unit Price"] = df["Unit Price"].fillna(df.groupby("Product Description")["Unit Price"].transform("median"))
print(df["Unit Price"].isna().sum())

df["Discount"] = df["Discount"].fillna(df["Discount"].median())
df["Units Sold"] = df["Units Sold"].fillna((df["Revenue"] / (df["Unit Price"] * (1 - df["Discount"]))).round())
print(df["Units Sold"].isna().sum())
print(df["Units Sold"].describe())

df["Region"] = df["Region"].fillna("Unknown")
df = df.drop_duplicates(subset="Order ID")
print(df.shape)

df.to_excel("clean_sales_data.xlsx", index=False)