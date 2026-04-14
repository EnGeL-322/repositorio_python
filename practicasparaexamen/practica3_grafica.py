import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return x**2 - x -2
    
x = np.linspace(0,2,400)
y = f(x)

plt.axhline(0) # axh  eje x 
plt.axvline(0) # axv eje y
plt.plot(x, y)
plt.grid(True)
plt.show()
