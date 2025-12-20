import numpy as np
from scipy.cluster.hierarchy import dendrogram, linkage
import matplotlib.pyplot as plt

# Sample data (2D points)
X = np.array([[1, 2], [2, 3], [5, 8], [6, 9], [1, 0], [5, 5]])

# Compute linkage (distance between clusters)
Z = linkage(X, method="ward")  # 'ward', 'single', 'complete', 'average'

# Plot dendrogram
plt.figure(figsize=(8, 5))
dendrogram(Z, labels=[1, 2, 3, 4, 5, 6])
plt.title("Hierarchical Clustering Dendrogram")
plt.xlabel("Data Points")
plt.ylabel("Distance")
plt.show()

