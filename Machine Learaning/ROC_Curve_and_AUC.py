#Customer Loan Default Prediction

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score,roc_curve,RocCurveDisplay
import matplotlib.pyplot as plt

age = [22, 25, 30, 35, 40, 45, 28, 32, 50, 55,
       23, 38, 42, 48, 29, 33, 52, 27, 44, 36]

salary = [20000, 25000, 30000, 40000, 50000, 60000, 22000, 28000, 70000, 80000,
          21000, 45000, 55000, 65000, 24000, 35000, 75000, 23000, 58000, 42000]

loan_amount = [50000, 60000, 80000, 90000, 100000, 120000, 55000, 70000, 150000, 180000,
               52000, 95000, 110000, 130000, 58000, 75000, 160000, 54000, 115000, 98000]

default = [1, 1, 0, 0, 0, 0, 1, 1, 0, 0,
           1, 0, 0, 0, 1, 1, 0, 1, 0, 1]

df = pd.DataFrame({
    "age": age,
    "salary": salary,
    "loan_amount": loan_amount,
    "default": default
})

x=df[["age","salary","loan_amount"]].to_numpy()
y=df["default"].to_numpy()

model = RandomForestClassifier(n_estimators=100,random_state=42)
x_train,x_test,y_train,y_test=train_test_split(x,y,stratify=y,random_state=42,test_size=0.2)
model.fit(x_train,y_train)
probability = model.predict_proba(x_test)
y_probability = model.predict_proba(x_test)[:, 1]
fpr, tpr, thresholds = roc_curve(y_test, y_probability)
auc = roc_auc_score(y_test, y_probability)
print("AUC Score:", auc)
RocCurveDisplay.from_predictions(y_test, y_probability)
plt.show()