import numpy as np
import matplotlib.pyplot as plt
import seaborn as sbn
data1 = np.random.normal(loc = 0, scale = 10, size=(10))
data2= np.random.normal(loc = 5, scale = 10, size=(10))
data3 = np.random.normal(loc = 10, scale = 10, size =(10))
sbn.displot(data1, kde= True, color = 'blue', label = "loc = 0, scale = 10")
sbn.displot(data2, kde= True, color = 'red', label = "loc = 5, scale = 10")
sbn.displot(data3, kde= True, color = 'orange', label = "loc = 10, scale = 10")
plt.legend()
plt.show()