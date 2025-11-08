# to join two np array, multiple method used can be join vertically horizentally or, cross way
# lets suppose we have two, 2D array want to join
import numpy as np
arr = np.array([[45,565,34,65,23], [45,23,98,3,6]])
arr2 = np.array([[8,5,9,7,6], [5,7,9,8,3]])
arr3 = np.concatenate((arr, arr2), axis = 1)
arr4 = np.concatenate((arr, arr2), axis = 0)
print('---print with axis 1 ----')
print(arr3)
print('---print with axis 0 ----')
print(arr4)