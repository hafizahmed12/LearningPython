import numpy as np
x = np.random.choice([3,5,7,8,9], p = [0.0,0.1,0.7,0.1,0.1], size = (100))
print(x)
#lets add another functionality in this code, count how much each number appears 
unique, count = np.unique(x, return_counts=True)
print(dict(zip(unique, count)))

