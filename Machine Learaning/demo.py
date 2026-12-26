# Student Learning Pattern Analysis

import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt

study_hours = [2, 3, 4, 5, 6, 7, 8, 9, 3, 5,
               6, 8, 4, 7, 9]

attendance = [60, 65, 70, 75, 80, 85, 90, 95, 68, 78,
              82, 92, 72, 88, 96]

assignment_score = [45, 50, 55, 60, 65, 75, 80, 90, 52, 62,
                    70, 85, 58, 78, 92]

library_hours = [1, 2, 2, 3, 4, 5, 6, 7, 2, 3,
                 4, 6, 2, 5, 7]

online_learning = [2, 3, 4, 4, 5, 6, 7, 8, 3, 5,
                   5, 7, 4, 6, 8]

df = pd.DataFrame({
    "study_hours": study_hours,
    "attendance": attendance,
    "assignment_score": assignment_score,
    "library_hours": library_hours,
    "online_learning": online_learning
})

x=df[["study_hours","attendance","assignment_score","library_hours","online_learning"]]

scaler=StandardScaler()
model=PCA()
x_scaler=scaler.fit_transform(x)
result=model.fit_transform(x_scaler)
print(result)
print(model.explained_variance_ratio_)
cumsum=model.explained_variance_ratio_.cumsum()
print(cumsum)

plt.plot(range(1, len(cumsum) + 1), cumsum, marker="o")
plt.axhline(y=0.95, linestyle="--")
plt.xlabel("Principal Component")
plt.ylabel("Cumulative")
plt.title("Student Learning Pattern Analysis")
plt.show()