import numpy as np
from sklearn.cluster  import MeanShift


x = np.array([[1,2], [1.5, 1.8], [5, 8], [8, 8], [1, 0.6], [9, 11]])
mean_shift = MeanShift()
mean_shift.fit(x)
labels = mean_shift.labels_
cluster_centers = mean_shift.cluster_centers_
print("Cluster centers:\n", cluster_centers)
print("Labels:\n", labels)