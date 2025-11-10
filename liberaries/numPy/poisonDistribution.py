import numpy as np
import matplotlib.pyplot as plt
import seaborn as sbn
x = np.random.poisson(lam=2, size=10)

#poison distribution produced value around the value given as lamda
#displot plot the number on graph and show() shows that function
#diffrence between normal and poison distribution
print("--Normal vs poison distribution--")
arr = np.random.normal(loc=50, scale=5, size=1000)
arr2 = np.random.poisson(lam=10, size=1000)
sbn.displot(arr, label= 'Normal Distribution', kind="kde" )
sbn.displot(arr2, label= 'Poison Distribution', kind="kde")
plt.legend()
plt.show()