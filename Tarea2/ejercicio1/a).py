import numpy as np
import matplotlib.pyplot as plt


def f1(x):
    return 9*x**2 + 8*x - 2


x_vals = np.linspace(-1.5, 0.5, 500)
y_vals = f1(x_vals)

plt.plot(x_vals, y_vals, label="y = 9x^2 + 8x - 2")
plt.axhline(0, color='black',linewidth=1)
plt.axvline(0, color='black',linewidth=1)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Gráfica de y = 9x^2 + 8x - 2')
plt.grid(True)
plt.legend()
plt.show()

#b)-1 y -0.2