#here we learn array function that is used to iteratee through all array it eliminate the nested loops 
import numpy as np
print('----Print With just Iteration----')
arr = np.array([[1,2,3,4,5], [6,7,8,9,10]])
for x in np.nditer(arr):
    print(x)
print('----Print With Data Type Change----')
#you can modify the array with extra given data types 
for x in np.nditer(arr, flags=['buffered'], op_dtypes=[float]):
    print(x)
print('----Print with Changed Data')
#it also alter or modified the array and print
for x in np.nditer(arr, op_flags=['readwrite']):
    x[...] = x * 2
    print(x)
print('----print with manipulating 2 arrays----')
arr1 = np.array([54,544,5457,53,5545])
arr2 = np.array([787,787,788569,1123,23])
for x,y in np.nditer([arr1, arr2], op_flags=['readwrite'] ):
    z = x + y
    print(z)
