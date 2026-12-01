#Linear Regression

import numpy as np
import sklearn
from sklearn.linear_model import LinearRegression

X = np.array([[500], [800], [1000], [1200], [1500]])
y = np.array([1500000, 2400000, 3000000, 3600000, 4500000])

model = LinearRegression()

model.fit(X, y)

prediction = model.predict([[1300]])

print("Predicted House Price:", prediction)


#Employee Salary Prediction


experience = [[1], [2], [3], [4], [5],
              [6], [7], [8], [9], [10]]

salary = [20000, 25000, 30000, 35000, 40000,
          45000, 50000, 55000, 60000, 65000]

X=np.array(experience)
y=np.array(salary)

model= LinearRegression()
model.fit(X,y)
prediction = int(input("Enter the years of experience: "))
print("Predicted Salary:", model.predict([[prediction]]))

model.coef_
print("Coefficient:", model.coef_)
model.intercept_
print("Intercept:", model.intercept_.round(2))