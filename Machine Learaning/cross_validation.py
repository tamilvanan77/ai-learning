# Employee Performance Prediction

import pandas as pd
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_predict

experience = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
              2, 3, 5, 7, 9]

performance_score = [45, 50, 55, 60, 65, 70, 75, 80, 90, 95,
                     48, 58, 68, 78, 88]

projects_completed = [1, 2, 2, 3, 4, 4, 5, 6, 7, 8,
                      1, 3, 4, 5, 7]

promotion = [0, 0, 0, 0, 0, 1, 1, 1, 1, 1,
             0, 0, 1, 1, 1]

df=pd.DataFrame({"experience":experience,"performance_score":performance_score,"projects_completed":projects_completed,"promotion":promotion})
x=df[["experience","performance_score","projects_completed"]].to_numpy()
y=df["promotion"].to_numpy()

model=LogisticRegression()
skf=StratifiedKFold(n_splits=5,shuffle=True,random_state=42)
score = cross_val_score(model,x,y,cv=skf)

print("Predicted promotion status:", score)
print("Average accuracy:", score.mean())
print("Standard deviation:", score.std())



