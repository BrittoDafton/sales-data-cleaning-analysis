import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

df = pd.read_excel("clean_sales_data.xlsx")
x=df[["Units Sold","Unit Price","Discount","Unit Cost"]]
y= df["Total Profit"]

x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, random_state=42)
print("Training set size:", x_train.shape)
print("Test set size:", x_test.shape)

model = LinearRegression()
model.fit(x_train, y_train)

predictions = model.predict(x_test)
print("MAE:", mean_absolute_error(y_test, predictions))
print("R2:", r2_score(y_test, predictions))

rf=RandomForestRegressor(n_estimators=100, random_state=42)
rf.fit(x_train, y_train)
rf_predictions = rf.predict(x_test)
print("Random Forest MAE:", mean_absolute_error(y_test, rf_predictions))
print("Random Forest R2:", r2_score(y_test, rf_predictions))

for name, score in zip(x.columns, rf.feature_importances_):
    print(name, round(score, 3))