import numpy as np
from sklearn.preprocessing import Binarizer

x = np.array([[1.5], [2.5], [3.5], [4.5], [5.5]])

binarizer = Binarizer(threshold=3.0)

model  = binarizer.fit_transform(x)
print("Original data:\n", x)
print("Binarized data:\n", model)
