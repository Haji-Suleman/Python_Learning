from sklearn.cluster import KMeans
import matplotlib.pyplot as plt

X = [[1,1],[1.5,2],[3,4],[5,7],[3.5,5],[4.5,5],[3.5,4.5]]

kmeans = KMeans(n_clusters=2)
kmeans.fit(X)

print(kmeans.labels_)
print(kmeans.cluster_centers_)

plt.scatter([p[0] for p in X],[p[1] for p in X],c=kmeans.labels_)
plt.show()