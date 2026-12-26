# Customer Shopping Segmentation

import pandas as pd
from sklearn.cluster import AgglomerativeClustering
from sklearn.preprocessing import StandardScaler
from scipy.cluster.hierarchy import linkage,dendrogram
import matplotlib.pyplot as plt

age = [20, 22, 25, 28, 30, 35, 40, 45, 50, 55,
       21, 26, 32, 38, 43]

annual_income = [18, 20, 25, 28, 35, 40, 50, 55, 65, 70,
                 19, 26, 38, 48, 58]

spending_score = [90, 85, 80, 75, 70, 65, 55, 45, 35, 25,
                  88, 78, 68, 58, 42]

df=pd.DataFrame({"age":age,"annual_income":annual_income,"spending_score":spending_score})
x=df[["age","annual_income","spending_score"]]

scaler = StandardScaler()
x = scaler.fit_transform(x)

model = AgglomerativeClustering(n_clusters=3,linkage="ward")
predict = model.fit_predict(x)

linked = linkage(x,method="ward")
dendrogram(linked)
df["cluster"] = predict
plt.scatter(df["annual_income"], df["spending_score"],
            c=predict, cmap="viridis")

plt.xlabel("Annual Income")
plt.ylabel("Spending Score")
plt.title("Customer Shopping Segmentation")
plt.show()