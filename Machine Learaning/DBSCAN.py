import pandas as pd
from sklearn.cluster import DBSCAN
from sklearn.preprocessing import StandardScaler



latitude = [
    12.9716, 12.9720, 12.9725, 12.9730, 12.9718,
    13.0827, 13.0830, 13.0835, 13.0840, 13.0829,
    11.0168, 11.0172, 11.0175, 11.0180, 11.0165,
    10.5000, 14.0000, 9.5000, 15.0000, 8.5000
]

longitude = [
    77.5946, 77.5950, 77.5955, 77.5960, 77.5948,
    80.2707, 80.2710, 80.2715, 80.2720, 80.2709,
    76.9558, 76.9562, 76.9565, 76.9570, 76.9555,
    75.0000, 82.0000, 78.0000, 79.0000, 80.0000
]

df = pd.DataFrame({
    "latitude": latitude,
    "longitude": longitude
})

x=df[["latitude","longitude"]]

scaler=StandardScaler()
x_scater=scaler.fit_transform(x)
model=DBSCAN(esp=2,min_samples=5)
prediction = model.fit_predict(x_scater)
print(model.labels_)
print(prediction)
