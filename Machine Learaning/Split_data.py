 # Split data

from sklearn.model_selection import train_test_split

X = [[1], [2], [3], [4], [5]]
y = [10, 20, 30, 40, 50]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print(X_train)
print(X_test)


#Create a model

from sklearn.linear_model import LinearRegression

X = [[1], [2], [3], [4], [5]]
y = [20000, 30000, 40000, 50000, 60000]

model = LinearRegression()
model.fit(X, y)

num = int(input("Enter a number: "))

prediction = model.predict([[num]])
print(prediction)

#Measure classification accuracy

from sklearn.metrics import accuracy_score

actual = ["Tamil"]
predicted = ["Tamil"]

accuracy = accuracy_score(actual, predicted)
print(accuracy)

#Inspect classification results

from sklearn.metrics import confusion_matrix

actual = [1, 0, 1, 1, 0]
predicted = [1, 0, 1, 0, 0]

print(confusion_matrix(actual, predicted))


# example code


from sklearn.model_selection import train_test_split

X = [[1], [2], [3], [4], [5],
     [6], [7], [8], [9], [10]]

y = [20, 30, 40, 50, 60,
     70, 80, 90, 100, 110]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Training features:", len(X_train))
print("Testing features:", len(X_test))

print("Training targets:", len(y_train))
print("Testing targets:", len(y_test))

from sklearn.model_selection import train_test_split


X = [[1], [2], [3], [4], [5],
     [6], [7], [8], [9], [10]]

y = [35, 40, 45, 50, 55,
     60, 65, 70, 75, 80]

X_train, X_test, Y_train, Y_test =train_test_split(X,y,test_size=0.2 ,random_state=42)

print("Training features:", len(X_train))
print("Testing features:", len(X_test))

print("Training targets:", len(y_train))
print("Testing targets:", len(y_test))