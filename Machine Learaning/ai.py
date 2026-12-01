applications = [
    "Face Recognition",
    "Spam Email Detection",
    "House Price Prediction",
    "Movie Recommendation",
    "Speech Recognition"
]

print(applications)
for app in applications:
    print(app)

print(len(applications))


applications=["House Price Prediction","Customer Segmentation","Game-Playing AI"]
print(applications)
for app in applications:
    print(app)
print(len(applications))


# Features and Labels

import pandas as pd

data = {
    "Hours_Studied": [2, 4, 6],
    "Attendance": [70, 80, 90],
    "Marks": [45, 65, 85]
}

df = pd.DataFrame(data)

X = df[["Hours_Studied", "Attendance"]]
y = df["Marks"]

print("Features:")
print(X)

print("Label:")
print(y)



#pratice

import pandas as pd

data = {
    "Experience": [1, 3, 5, 8, 10],
    "Education": [12, 15, 16, 18, 18],
    "Salary": [22000, 35000, 50000, 75000, 90000]
}

df=pd.DataFrame(data)

X=df[["Experience","Education"]]
Y=df["Salary"]

print("Features:")
print(X)
print("Lable")
print(Y)
