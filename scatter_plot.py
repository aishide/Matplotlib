#Scatter plot plotting code 

#import libraryatplotlib
pip install matplotlib
import matplotlib.pyplot as plt 

#data
x = [34, 67, 54, 6 , 23]
y = [ 76, 23, 56, 76, 4]

#plot the scatterplot 
plt.scatter(x, y , color='red', marker='^', s= 70, alpha=0.8)

#labels of the plot
plt.label("Scatter plot plotting")
plt.xlabel("x axis")
plt.ylabel(" y axis")
plt.grid(True , linestye='--', alpha = 0.8)

#Display the plot 
plt.show()
