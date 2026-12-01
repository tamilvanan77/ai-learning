import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

X = np.array([[1], [2], [3], [4], [5],
              [6], [7], [8], [9], [10]])

y = np.array([20000, 25000, 30000, 35000, 40000,
              45000, 50000, 55000, 60000, 65000])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LinearRegression()

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("Actual Salary:", y_test)
print("Predicted Salary:", predictions)

print("R2 Score:", model.score(X_test, y_test))

print("MAE:", mean_absolute_error(y_test, predictions))

#House Price Prediction

house_size = [[500], [700], [900], [1100], [1300],
              [1500], [1700], [1900], [2100], [2300],
              [2500], [2700], [2900], [3100], [3300]]

house_price = [1500000, 2100000, 2700000, 3300000, 3900000,
               4500000, 5100000, 5700000, 6300000, 6900000,
               7500000, 8100000, 8700000, 9300000, 9900000]

X = np.array(house_size)
y = np.array(house_price)

X_train, X_test, y_train, y_test = train_test_split( X, y, test_size=0.2, random_state=42)
model = LinearRegression()
model.fit(X_train, y_train)
predictions = model.predict(X_test)
print("Actual House Prices:", y_test)
print("Predicted House Prices:", predictions)
print("R2 Score:", model.score(X_test, y_test))
print("MAE:", mean_absolute_error(y_test, predictions))
future_prediction = int(input("Enter the size of the house for future prediction: "))
predicted_price = model.predict([[future_prediction]])
print("Predicted House Price for size", future_prediction, "is:", predicted_price,"Rs.")