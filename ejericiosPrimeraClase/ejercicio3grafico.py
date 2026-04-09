import matplotlib.pyplot as plt
import numpy as np
import math

def f3(x):
    return math.exp(x) + x**3 + 2*x**2 + 10*x - 20

x = np.linspace(-2, 3, 400)
y = [f3(i) for i in x]

plt.plot(x, y, label=r'$e^x + x^3 + 2x^2 + 10x - 20$', color='red')
plt.axhline(0, color='black',linewidth=0.5)
plt.axvline(0, color='black',linewidth=0.5)
plt.title(r'Gráfico de $e^x + x^3 + 2x^2 + 10x - 20$')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.grid(True)
plt.legend()
plt.show()