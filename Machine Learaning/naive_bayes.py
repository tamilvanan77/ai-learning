from sklearn.naive_bayes import GaussianNB
from sklearn.model_selection import train_test_split
import pandas as pd
from sklearn.metrics import accuracy_score,confusion_matrix
age = [22, 25, 28, 30, 35, 40, 45, 50, 23, 32,
       38, 42, 27, 48, 33]

salary = [20000, 25000, 30000, 35000, 45000,
          50000, 60000, 65000, 22000, 40000,
          48000, 55000, 28000, 70000, 42000]

website_time = [5, 8, 10, 12, 20, 25, 30, 35,
                6, 18, 22, 28, 9, 40, 19]

purchase = [0, 0, 0, 0, 1, 1, 1, 1,
            0, 1, 1, 1, 0, 1, 1]

df=pd.DataFrame({"age":age,"salary":salary,"website_time":website_time,"purchase":purchase})

x=df[["age","salary","website_time"]].to_numpy()
y=df["purchase"].to_numpy()

x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)

model = GaussianNB()
model.fit(x_train,y_train)

y_age=int(input("Enter the age :"))
Y_salary=int(input("Enter the Salary :"))
website =int(input("Enter the website Time :"))

prediction=model.predict([[y_age,Y_salary,website]])

print("Accuracy",accuracy_score(y_test,model.predict(x_test)))
print("confusion matrix",confusion_matrix(y_test,model.predict(x_test)))

if prediction[0]==1:
    print("Purchase")
else:
    print("Not Purchase")
