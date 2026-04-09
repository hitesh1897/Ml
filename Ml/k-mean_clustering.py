import numpy as np
from sklearn.cluster import KMeans


x = np.array([[1,2], [1.5, 1.8], [5, 8], [8, 8], [1, 0.6], [9, 11]])

kmeans = KMeans(n_clusters=2 , random_state=0)

labels = kmeans.fit(x)
center_clusters = kmeans.cluster_centers_
print("Cluster centers:\n", center_clusters)
print("Labels:\n", labels.labels_)
