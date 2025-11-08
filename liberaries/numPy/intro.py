import numpy as np
arr0 = np.array(42)
print(arr0)
arr = np.array([1,2,3,4,5])
print(arr)
print(type(arr) )
# creating 2D array
arr1 = np.array([[1,2,3], [4,5,6]])
print(arr1)
print(arr1.shape)
#creating 3D array
arr2 = np.array([[[1,2,3,4,5],[6,7,8,9,10]],[[1,2,3,4,5], [6,7,8,9,10]]])
print(arr2)
print(arr0.ndim)
print(arr.ndim)
print(arr1.ndim)
print(arr2.ndim)