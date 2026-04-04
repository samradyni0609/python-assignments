import os
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler

# Create output folder
os.makedirs("outputs", exist_ok=True)

# -----------------------------
# Step 1: Load Dataset
# -----------------------------
df = pd.read_csv("student_performance_ml.csv")

print("Dataset:\n", df.head())

# -----------------------------
# Step 2: Select Features
# -----------------------------
# Do NOT include FinalResult
X = df[["StudyHours", "Attendance", "PreviousScore", 
        "AssignmentsCompleted", "SleepHours"]]

# -----------------------------
# Step 3: Scaling
# -----------------------------
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# -----------------------------
# Step 4: Apply KMeans
# -----------------------------
kmeans = KMeans(n_clusters=3, random_state=42)
df["Cluster"] = kmeans.fit_predict(X_scaled)

# -----------------------------
# Step 5: Label Clusters
# -----------------------------
# Based on average performance
cluster_means = df.groupby("Cluster").mean()

# Sort clusters by performance (PreviousScore)
sorted_clusters = cluster_means["PreviousScore"].sort_values().index

label_map = {
    sorted_clusters[0]: "Struggling Students",
    sorted_clusters[1]: "Average Students",
    sorted_clusters[2]: "Top Performers"
}

df["Category"] = df["Cluster"].map(label_map)

print("\nClustered Data:\n", df)

# -----------------------------
# Step 6: Visualization
# -----------------------------
plt.scatter(df["PreviousScore"], df["StudyHours"], c=df["Cluster"])
plt.xlabel("Previous Score")
plt.ylabel("Study Hours")
plt.title("Student Performance Clusters")

plt.savefig("outputs/clusters.png")
plt.show()

# -----------------------------
# Step 7: Cluster Summary
# -----------------------------
print("\nCluster Summary:\n")
print(df.groupby("Category").mean())