from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
import pandas as pd
from sklearn.tree import plot_tree
from sklearn.metrics import accuracy_score,confusion_matrix
import matplotlib.pyplot as plt

hours_studied = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
                 2, 4, 6, 8, 10]

attendance = [40, 45, 50, 55, 60, 65, 70, 75, 80, 90,
              42, 58, 68, 78, 95]

previous_marks = [30, 35, 40, 45, 50, 55, 60, 65, 75, 85,
                  32, 48, 58, 70, 90]

result = [0, 0, 0, 0, 1, 1, 1, 1, 1, 1,
          0, 0, 1, 1, 1]

df=pd.DataFrame({"Hours_studied":hours_studied,"attendance":attendance,"previous_marks":previous_marks,"result":result})
x=df[["Hours_studied","attendance","previous_marks"]].to_numpy()
y=df["result"].to_numpy()

model = DecisionTreeClassifier(max_depth=3,random_state=42)

train_x,test_x,train_y,test_y=train_test_split(x,y,test_size=0.2,random_state=42)
model.fit(train_x,train_y)
h_studied=float(input("Enter the Studie Hours :"))
attend=int(input("Enter the Attendence :"))
mark=int(input("Enter the Mark :"))
prediction=model.predict([[h_studied,attend,mark]])
print("Accuracy",accuracy_score(test_y,model.predict(test_x)))

plot_tree(model, filled=True)
plt.show()

#Customer Loan Approval Prediction

income = [20000, 25000, 30000, 35000, 40000,
          45000, 50000, 55000, 60000, 65000,
          22000, 32000, 42000, 52000, 62000]

credit_score = [400, 450, 500, 550, 600,
                650, 700, 750, 800, 850,
                420, 520, 620, 720, 820]

loan_amount = [500000, 450000, 400000, 350000, 300000,
               250000, 200000, 180000, 150000, 100000,
               480000, 380000, 280000, 220000, 130000]

approved = [0, 0, 0, 0, 1,
            1, 1, 1, 1, 1,
            0, 0, 1, 1, 1]

df=pd.DataFrame({"income":income,"credit_score":credit_score,"loan_amount":loan_amount,"approved":approved})
x=df[["income","credit_score","loan_amount"]].to_numpy()
y=df["approved"].to_numpy()
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2,random_state=42)
model=DecisionTreeClassifier(max_depth=3,random_state=42)
model.fit(x_train,y_train)
income_amount=float(input("Enter Your Income :"))
credit_s=float(input("Enter Your Credit Score :"))
l_amount=float(input("Enter your loan Amount :"))
prediction=model.predict([[income_amount,credit_s,l_amount]])
print("Accuracy",accuracy_score(y_test,model.predict(x_test)))
print("Confusion Matrix:")
print(confusion_matrix(y_test,model.predict(x_test)))
plot_tree(model, filled=True)
plt.show()

if prediction[0]==1:
    print("Congratulations! Your loan is approved.")
else:
    print("Your loan is Rejected")
    print("Better Luck next time")
