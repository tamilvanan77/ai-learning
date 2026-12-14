
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import pandas as pd
import matplotlib.pyplot as plt

# Dataset
age = [19, 21, 22, 25, 28, 30, 35, 40, 45, 50,
       23, 27, 32, 38, 42]

annual_income = [15, 18, 20, 25, 30, 35, 45, 50, 60, 70,
                 22, 28, 40, 48, 55]

shopping_score = [85, 90, 80, 75, 70, 65, 60, 55, 40, 30,
                  88, 78, 68, 50, 45]

# Create DataFrame
df = pd.DataFrame({
    "age": age,
    "annual_income": annual_income,
    "shopping_score": shopping_score
})

# Select features
x = df[["age", "annual_income", "shopping_score"]]

# Feature scaling
scaler = StandardScaler()
x_scaled = scaler.fit_transform(x)

# Create K-Means model
model = KMeans(
    n_clusters=3,
    random_state=42,
    n_init=10
)

# Train model
model.fit(x_scaled)

# Get cluster labels
df["cluster"] = model.labels_

print("Cluster Labels:")
print(model.labels_)

# Display cluster centers
print("\nCluster Centers:")
print(model.cluster_centers_)

# Display inertia
print("\nInertia:")
print(model.inertia_)

# New customer prediction
new_customer = pd.DataFrame({
    "age": [26],
    "annual_income": [32],
    "shopping_score": [72]
})

new_scaled = scaler.transform(new_customer)

prediction = model.predict(new_scaled)

print("\nCustomer Cluster:", prediction[0])

# Visualize clusters
plt.figure(figsize=(8, 5))

for cluster in range(3):
    cluster_data = df[df["cluster"] == cluster]

    plt.scatter(
        cluster_data["annual_income"],
        cluster_data["shopping_score"],
        label=f"Cluster {cluster}"
    )

# Display centroids (income and shopping score)
centers = scaler.inverse_transform(model.cluster_centers_)

plt.scatter(
    centers[:, 1],
    centers[:, 2],
    marker="X",
    s=200,
    label="Centroids"
)

plt.xlabel("Annual Income")
plt.ylabel("Shopping Score")
plt.title("Customer Segmentation using K-Means")
plt.legend()
plt.show()

