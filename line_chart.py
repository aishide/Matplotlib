pip install matplotlib 
import matplotlib.pyplot as plt

sweet = [ "gulab jamun", "motichur", "kaju katli"]
sales = [ 23, 56, 12 ]

plt.plot(sweet , sales, marker ='o' , color = 'red' , linestyle='-')

plt.title("Sweet sales")
plt.xlabel("sweets")
plt.ylabel("sales of december")

plt.graph(show)
plt.show