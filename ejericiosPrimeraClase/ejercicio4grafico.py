import matplotlib.pyplot as plt
import numpy as np
import math

def f4(x):
    return np.sin(x) - (1 / np.sin(x)) + 1

x = np.linspace(0.1, 2 * np.pi, 400)  
y = [f4(i) for i in x]

plt.plot(x, y, label=r'$\sin(x) - \csc(x) + 1$', color='purple')
plt.axhline(0, color='black',linewidth=0.5)
plt.axvline(0, color='black',linewidth=0.5)
plt.title(r'Gráfico de $\sin(x) - \csc(x) + 1$')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.grid(True)
plt.legend()
plt.show()