import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score,confusion_matrix
from sklearn.tree import plot_tree 
import matplotlib.pyplot as plt






hours_studied = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
                 2, 4, 6, 8, 10]

attendance = [40, 45, 50, 55, 60, 65, 70, 75, 80, 90,
              42, 58, 68, 78, 95]

previous_marks = [30, 35, 40, 45, 50, 55, 60, 65, 75, 85,
                  32, 48, 58, 70, 90]

result = [0, 0, 0, 0, 1, 1, 1, 1, 1, 1,
          0, 0, 1, 1, 1]

df=pd.DataFrame({"hours_studied":hours_studied,"attendance":attendance,"previous_marks":previous_marks,"result":result})
x=df[["hours_studied","attendance","previous_marks"]].to_numpy()
y=df["result"].to_numpy()

model=RandomForestClassifier(n_estimators=100,random_state=42)
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)
model.fit(x_train,y_train)

h_studied=float(input("Enter the study hours :"))
attend=int(input("Enter the Attendance :"))
mark=int(input("Enter your mark :"))
prediction=model.predict([[h_studied,attend,mark]])

print("Accuracy",accuracy_score(y_test,model.predict(x_test)))
print("confution Matrix",confusion_matrix(y_test,model.predict(x_test)))

plot_tree(model.estimators_[0],filled=True)
plt.show()

if prediction[0]==1:
    print("Student Pass")
else:
    print("Student Fail")

print("probability of passing the exam is",model.predict_proba([[h_studied,attend,mark]])[0][1]*100,"%")