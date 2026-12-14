from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import pandas as pd
import matplotlib.pyplot as plot
# Fitness Center Member Segmentation

age = [18, 20, 22, 25, 28, 30, 35, 38, 40, 45,
       21, 24, 27, 32, 42]

workout_days = [1, 2, 2, 3, 4, 5, 5, 6, 6, 7,
                2, 3, 4, 5, 7]

monthly_spending = [500, 700, 800, 1000, 1500, 2000, 2200,
                    2500, 2800, 3000, 750, 1200, 1600,
                    2100, 3200]

df=pd.DataFrame({"age":age,"workout_days":workout_days,"monthly_spending":monthly_spending})
x=df[["age","workout_days","monthly_spending"]]

scaler=StandardScaler()
x_scaler=scaler.fit_transform(x)
model=KMeans(n_clusters=3,random_state=42,n_init=10)

model.fit(x_scaler)
df["cluster"]=model.labels_
print(model.labels_)
print(model.cluster_centers_)
print(model.inertia_)

age=int(input("Enter the age :"))
w_days=int(input("Enter the Work Days :"))
m_spending=int(input("Enter the monthly spending :"))


new_custmor=pd.DataFrame({"age":age,"w_days":workout_days,"m_spending":monthly_spending})
new_scaler=scaler.fit_transform(new_custmor)
prediction=model.predict(new_custmor)

print("The prediction is ",prediction[0])