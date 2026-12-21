import streamlit as st
import pandas as pd
from sklearn.ensemble import RandomForestRegressor

st.title("Sales Profit Predictor")

df= pd.read_excel("clean_sales_data.xlsx")
x=df[["Units Sold","Unit Price","Discount","Unit Cost"]]
y= df["Total Profit"]

model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(x, y)

st.write("Model trained on", len(df), "orders")

st.subheader("Try a new order")

units = st.slider("Units Sold", 1, 20, 10)
price = st.number_input("Unit Price", value=10000)
cost = st.number_input("Unit Cost", value=7000)
discount = st.selectbox("Discount", [0.0, 0.05, 0.10, 0.15, 0.20])

if st.button("Predict profit"):
    new_order = pd.DataFrame([[units, price, discount, cost]], columns=x.columns)
    result = model.predict(new_order)[0]
    st.success(f"Predicted profit: {result:,.0f}")