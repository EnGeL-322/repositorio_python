import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return 1/x**6 + 35/x**3 + 216

x = np.linspace(-1, -0.01, 2000)  # evita x=0 porque no existe
y = f(x)

plt.figure(figsize=(8,5))
plt.plot(x, y, label='f(x) = 1/x^6 + 35/x^3 + 216')
plt.axhline(0, color='black', linewidth=0.8)
plt.axvline(0, color='black', linewidth=0.8)
plt.xlim(-1, 0)
plt.ylim(-300, 300)
plt.grid(True)
plt.legend()
plt.xlabel("x")
plt.ylabel("f(x)")
plt.title("Gráfica de la función")
plt.show()