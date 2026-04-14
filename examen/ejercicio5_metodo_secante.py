import math
import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return math.cos(2*x) - 5*x**3 + 4*x

def secante(f, x0, x1, tol=0.0001, max_iter=100):
    print("iter\tx(i-1)\t\tx(i)\t\tx(i+1)\t\terror")
    for i in range(1, max_iter + 1):
        f0 = f(x0)
        f1 = f(x1)

        if (f1 - f0) == 0:
            print("Division entre cero.")
            return None

        x2 = x1 - f1*(x1 - x0)/(f1 - f0)
        error = abs(x2 - x1)

        print(f"{i}\t{x0:.8f}\t{x1:.8f}\t{x2:.8f}\t{error:.8f}")

        if error < tol:
            return x2

        x0, x1 = x1, x2

    return x1

# Grafica
x = np.linspace(-2, 3, 1000)
y = [f(xi) for xi in x]

plt.figure(figsize=(8,5))
plt.plot(x, y, label='y = cos(2x) - 5x^3 + 4x')
plt.axhline(0, linewidth=0.8)
plt.axvline(0, linewidth=0.8)
plt.grid(True)
plt.legend()
plt.title('Metodo de la Secante')
plt.show()

print("\nCaso [-1.5, -1]")
r1 = secante(f, -1.5, -1, 0.0001)
print("Raiz aproximada =", r1)

print("\nCaso [0, 0.5]")
r2 = secante(f, 0, 0.5, 0.0001)
print("Raiz aproximada =", r2)

print("\nCaso [0.4, 1.2]")
r3 = secante(f, 0.4, 1.2, 0.0001)
print("Raiz aproximada =", r3)