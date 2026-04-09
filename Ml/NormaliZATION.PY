from sklearn.preprocessing import MinMaxScaler
import numpy as np


x = np.array([[10],[20],[30],[40],[50]])


minmax  = MinMaxScaler()
models = minmax.fit_transform(x)

print("Original data:\n", x)
print("Normalized data:\n", models)