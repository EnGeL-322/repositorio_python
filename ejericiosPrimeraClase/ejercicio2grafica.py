import matplotlib.pyplot as plt
import numpy as np
import math


def f2(x):
    return x * np.log(x) - 10


x = np.linspace(0.1, 5, 400)  
y = [f2(i) for i in x]

plt.plot(x, y, label=r'$x \log(x) - 10$', color='green')
plt.axhline(0, color='black',linewidth=0.5)
plt.axvline(0, color='black',linewidth=0.5)
plt.title(r'Gráfico de $x \log(x) - 10$')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.grid(True)
plt.legend()
plt.show()