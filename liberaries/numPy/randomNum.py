import numpy as np
print('----Randomizing 1D array----')
x = np.random.randint(100, size =(5))
print(x)
#this import used numpy random method
print('----Randomizing 2D array----')
y = np.random.randint(200, size=(3,6))
print(y)
# we can create a array of repeated random numbers with the given array
print('---Random Array with the help of giving array----')
arr = np.array([9,7,6,8,2,4])
z = np.random.choice(arr, size = (3,3))
print(z)