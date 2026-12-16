pip install matplotlib 
import matplotlib.pyplot as plt

#Data 
x = [2, 5, 4, 3, 9]
y = [5, 2, 3, 8, 6]

# Creating the plot 
# Order doesnt matter in the parameters here 
plt.plot(x, y, marker='o', color = 'blue', linestyle = '-')


#add label and title
plt.title("Simple line plot")
plt.xlabel("X axis")
plt.ylabel("y axis")

#display the plot 
plt.grid(True)
plt.show()
