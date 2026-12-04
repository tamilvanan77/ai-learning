
import pandas as pd

from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix

# 1. Dataset
hours_studied = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
                 2, 4, 6, 8, 10]

attendance = [40, 45, 50, 55, 60, 65, 70, 75, 80, 90,
              42, 58, 68, 78, 95]

previous_marks = [30, 35, 40, 45, 50, 55, 60, 65, 75, 85,
                  32, 48, 58, 70, 90]

# 0 = Fail, 1 = Pass
result = [0, 0, 0, 0, 1, 1, 1, 1, 1, 1,
          0, 0, 1, 1, 1]

# 2. Create DataFrame
df = pd.DataFrame({
    "Hours_Studied": hours_studied,
    "Attendance": attendance,
    "Previous_Marks": previous_marks,
    "Result": result
})

print("Student Dataset:")
print(df)

# 3. Separate Features (X) and Label (y)
X = df[["Hours_Studied", "Attendance", "Previous_Marks"]].to_numpy()
y = df["Result"].to_numpy()

print("\nShape of X:", X.shape)
print("Shape of y:", y.shape)

# 4. Split training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 5. Create Logistic Regression model
model = LogisticRegression()

# 6. Train the model
model.fit(X_train, y_train)

# 7. Predict test data
y_prediction = model.predict(X_test)

print("\nActual Results:", y_test)
print("Predicted Results:", y_prediction)

# 8. Evaluate model
accuracy = accuracy_score(y_test, y_prediction)
print("\nAccuracy:", accuracy * 100, "%")

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_prediction))

# 9. Get new student details
hours = float(input("\nEnter hours studied: "))
attendance_value = float(input("Enter attendance percentage: "))
marks = float(input("Enter previous exam marks: "))

# 10. Predict new student result
new_student = [[hours, attendance_value, marks]]

prediction = model.predict(new_student)

probability = model.predict_proba(new_student)

if prediction[0] == 1:
    print("\nPredicted Result: PASS")
else:
    print("\nPredicted Result: FAIL")

print("Pass Probability:", probability[0][1] * 100, "%")
print("Fail Probability:", probability[0][0] * 100, "%")



# Student Pass/Fail Prediction Project

hours_studied = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
                 2, 4, 6, 8, 10]

attendance = [40, 45, 50, 55, 60, 65, 70, 75, 80, 90,
              42, 58, 68, 78, 95]

previous_marks = [30, 35, 40, 45, 50, 55, 60, 65, 75, 85,
                  32, 48, 58, 70, 90]

result = [0, 0, 0, 0, 1, 1, 1, 1, 1, 1,
          0, 0, 1, 1, 1]

df=pd.DataFrame({"Hours_studied":hours_studied,"Attendance":attendance,"Previous_Marks":previous_marks,"Result":result})
x=df[["Hours_studied","Attendance","Previous_Marks"]].to_numpy()
y=df["Result"].to_numpy()

model=LogisticRegression()
x_train,x_test,y_train,y_test = train_test_split(x,y,test_size=0.2,random_state=42)
model.fit(x_train,y_train)

h_studied=float(input("Enter the Study Hours :"))
a=int(input("Enter the attendance :"))
mark=int(input("Enter the Mark :"))

prediction=model.predict([[h_studied,a,mark]])


if prediction[0]==1:
    print("The student is pass")
else:
    print("The student is fail")

print("Accuracy",accuracy_score(y_test,model.predict(x_test)))
print("confusion Matrix",confusion_matrix(y_test,model.predict(x_test)))

print("Pass Probability",model.predict_proba([[h_studied,a,mark]])[0][1]*100)