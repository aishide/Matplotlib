pip install matplotlib 
import matplotlib.pyplot as plt
import numpy as np 

data = np.random.randn(1000)

plt.hist(data, color='green', edgecolor='black', alpha=0.7, bins=30)

plt.title("Histogram")
plt.xlabel('value')
plt.ylabel('frequency')

plt.show()
