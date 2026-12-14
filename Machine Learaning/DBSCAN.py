
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import DBSCAN

# Delivery Location Dataset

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

# Create DataFrame
df = pd.DataFrame({
    "latitude": latitude,
    "longitude": longitude
})

# Select features
x = df[["latitude", "longitude"]]

# Convert latitude and longitude to radians
coordinates = np.radians(x)

# Create DBSCAN model
earth_radius = 6371

model = DBSCAN(
    eps=2 / earth_radius,
    min_samples=5,
    metric="haversine"
)
# Fit and predict
prediction = model.fit_predict(coordinates)

# Add cluster labels
df["cluster"] = prediction

print("Cluster Results:")
print(df)

# Count clusters (excluding noise)
unique_labels = set(prediction)
n_clusters = len(unique_labels - {-1})

# Count noise points
n_noise = np.sum(prediction == -1)

print("Number of clusters:", n_clusters)
print("Number of noise points:", n_noise)

# Visualize clusters
plt.figure(figsize=(10, 6))

plt.scatter(
    df["longitude"],
    df["latitude"],
    c=prediction,
    cmap="viridis",
    s=80
)

plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.title("DBSCAN Delivery Location Clustering")
plt.colorbar(label="Cluster ID")
plt.grid(True)
plt.show()
