from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split

import numpy as np

hours_studied = [[1], [2], [3], [4], [5],
                 [6], [7], [8], [9], [10],
                 [2], [4], [6], [8], [10]]

result = [0, 0, 0, 0, 1,
          1, 1, 1, 1, 1,
          0, 0, 1, 1, 1]
x=np.array(hours_studied)
y=np.array(result)

x_train,x_test,y_train,y_test=train_test_split(x,y, test_size=0.2, random_state=42)
model=LogisticRegression()
model.fit(x_train,y_train)
input_hours=int(input("Enter the number of hours studied: "))
prediction = model.predict([[input_hours]])

if prediction[0]==1:
    print("The student is likely to pass the exam.")
else:
    print("The student is likely to fail the exam.")

print("The student probability of passing the exam is:", model.predict_proba([[input_hours]])[0][1].round(2))
print("Accuracy of the model is:",accuracy_score(y_test, model.predict(x_test)))
