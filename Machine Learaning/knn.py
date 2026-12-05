from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score,confusion_matrix
import pandas as pd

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

model=KNeighborsClassifier(n_neighbors=3)
scaling=StandardScaler()

x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)

x_train=scaling.fit_transform(x_train)
x_test=scaling.transform(x_test)

model.fit(x_train,y_train)

h_studied=float(input("Enter the study Hours :"))
attend=int(input("Enter the Attendence :"))
mark=int(input("Enter Your mark :"))
data = scaling.transform([[h_studied,attend,mark]])
prediction=model.predict(data)
print("prediction is :",prediction)

if prediction[0]==1:
    print("The studen is pass")
else:
    print("The studen is fail")

print("Accuracy is :",accuracy_score(y_test,model.predict(x_test)))
print("Confusin Matrix :",confusion_matrix(y_test,model.predict(x_test)))
