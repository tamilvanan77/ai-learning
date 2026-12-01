import numpy as np
from sklearn.model_selection import train_test_split

X = np.array([[1], [2], [3], [4], [5],
              [6], [7], [8], [9], [10]])

y = np.array([20000, 25000, 30000, 35000, 40000,
              45000, 50000, 55000, 60000, 65000])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Training data:", len(X_train))
print("Testing data:", len(X_test))

# salary data for training and testing

experience = [[1], [2], [3], [4], [5],
              [6], [7], [8], [9], [10],
              [11], [12], [13], [14], [15]]

salary = [20000, 25000, 30000, 35000, 40000,
          45000, 50000, 55000, 60000, 65000,
          70000, 75000, 80000, 85000, 90000]
x=np.array(experience)
y=np.array(salary)

x_train,x_test,y_train,y_test=train_test_split(x,y, test_size=0.2, random_state=42)
print("Training data:", len(x_train))
print("Testing data:", len(x_test))

