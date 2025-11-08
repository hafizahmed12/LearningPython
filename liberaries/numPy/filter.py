import numpy as np
arr = np.array([42,43,41,45])
filterArray = []
for x in arr:
    if x > 42:
        filterArray.append(True)
    else:
        filterArray.append(False)
newArr = arr[filterArray]
print(filterArray)
print(newArr)