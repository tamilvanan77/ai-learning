# Project: Mobile Phone Feature Analysis using pca

import pandas as pd
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt

battery = [3000, 3500, 4000, 4500, 5000, 3200, 3800, 4200, 4800, 5200,
           3100, 3600, 4100, 4600, 4900]

camera = [12, 16, 20, 24, 48, 13, 18, 22, 32, 64,
          14, 17, 25, 40, 50]

ram = [3, 4, 4, 6, 8, 3, 4, 6, 8, 12,
       3, 4, 6, 8, 10]

storage = [32, 64, 64, 128, 256, 32, 64, 128, 256, 512,
           32, 64, 128, 256, 256]

screen_size = [5.5, 5.8, 6.0, 6.2, 6.7, 5.6, 5.9, 6.1, 6.5, 6.8,
               5.5, 5.9, 6.2, 6.4, 6.6]

df = pd.DataFrame({
    "battery": battery,
    "camera": camera,
    "ram": ram,
    "storage": storage,
    "screen_size": screen_size
})

x=df[["battery","camera","ram","storage","screen_size"]]
scaler=StandardScaler()
model=PCA(n_components=2)

x_scaler=scaler.fit_transform(x)
result=model.fit_transform(x_scaler)
print(result)
radio=model.explained_variance_ratio_
print(radio)
print(sum(radio))

plt.scatter(result[:,0],result[:,1])
plt.xlabel("Principal Component 1") 
plt.ylabel("Principal Component 2")
plt.title("PCA of Mobile Phone Features")
plt.show()

print(result[:,0])