import matplotlib.pyplot as plt
import numpy as np
import math
def f1(x):
    return math.exp(x) + math.pow(2.0, -x) + 2 * math.cos(x) - 6


x = np.linspace(-2, 4, 400)
y = [f1(i) for i in x]

plt.plot(x, y, label=r'$e^x + 2^{-x} + 2\cos(x) - 6$', color='blue')
plt.axhline(0, color='black',linewidth=0.5)
plt.axvline(0, color='black',linewidth=0.5)
plt.title(r'Gráfico de $e^x + 2^{-x} + 2\cos(x) - 6$')
plt.xlabel('x')
plt.ylabel('f(x)')
plt.grid(True)
plt.legend()
plt.show()