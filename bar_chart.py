pip install matplotlib
import matplotlib.pyplot as plt

Fruit = ["Apple" , "Banana", "Orange", "Guava"]
Sales = [34, 76, 34, 23]

plt.bar(Fruit , Sales , color="red", edgecolor ="Black")

plt.title("Fruit Sales Bar Chart")
plt.xlabel("Fruit")
plt.ylabel("Sales")

plt.show
