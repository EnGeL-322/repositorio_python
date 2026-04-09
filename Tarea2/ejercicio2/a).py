import numpy as np
import matplotlib.pyplot as plt
import math

def f1(x):
    return np.sin(x) + x**2


x_vals = np.linspace(-2, 2, 500)
y_vals = f1(x_vals)


plt.plot(x_vals, y_vals, label=r'$y = \sin(x) + x^2$')
plt.axhline(0, color='black',linewidth=1)
plt.axvline(0, color='black',linewidth=1)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Gráfica de y = sin(x) + x^2')
plt.grid(True)
plt.legend()
plt.show()