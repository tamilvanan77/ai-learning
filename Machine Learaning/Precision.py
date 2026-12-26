# Customer Churn Prediction
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import f1_score,precision_score,classification_report,recall_score

import pandas as pd

age = [22, 25, 30, 35, 40, 45, 28, 32, 50, 55,
       23, 38, 42, 48, 29, 33, 52, 27, 44, 36]

monthly_charges = [500, 600, 700, 800, 900, 950, 550, 650, 1000, 1100,
                   520, 850, 920, 980, 580, 720, 1050, 530, 890, 760]

tenure_months = [2, 5, 8, 12, 18, 24, 3, 9, 30, 36,
                 1, 15, 20, 28, 6, 11, 32, 4, 22, 14]

churn = [1, 1, 0, 0, 0, 0, 1, 1, 0, 0,
         1, 0, 0, 0, 1, 1, 0, 1, 0, 1]

df = pd.DataFrame({
    "age": age,
    "monthly_charges": monthly_charges,
    "tenure_months": tenure_months,
    "churn": churn
})

x=df[["age","monthly_charges","tenure_months"]].to_numpy()

y=df["churn"].to_numpy()

model = DecisionTreeClassifier(max_depth=3,random_state=42)
x_train,x_test,y_train,y_test = train_test_split(x,y,random_state=42,test_size=0.2)

model.fit(x_train,y_train)
prediction = model.predict(x_test)

print("prediction :",precision_score(y_test,prediction) )
print("F1 Score :",f1_score(y_test,prediction) )
print("Classification Report :",classification_report(y_test,prediction) )
print("Recall Score :",recall_score(y_test,prediction) )