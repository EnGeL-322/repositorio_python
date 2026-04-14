import math
import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return x * math.exp(2*x) - 3

def df(x):
    return math.exp(2*x) * (1 + 2*x)

def newton_raphson(f, df, x0, tol=0.0001, max_iter=100):
    print("iter\txn\t\tf(xn)\t\terror")
    for i in range(1, max_iter + 1):
        fx = f(x0)
        dfx = df(x0)

        if dfx == 0:
            print("Derivada cero.")
            return None

        x1 = x0 - fx/dfx
        error = abs(x1 - x0)

        print(f"{i}\t{x1:.8f}\t{f(x1):.8f}\t{error:.8f}")

        if error < tol:
            return x1

        x0 = x1

    return x0

# Grafica
x = np.linspace(-1, 2, 1000)
y = [f(xi) for xi in x]

plt.figure(figsize=(8,5))
plt.plot(x, y, label='y = x*e^(2x) - 3')
plt.axhline(0, linewidth=0.8)
plt.axvline(0, linewidth=0.8)
plt.grid(True)
plt.legend()
plt.title('Metodo Newton-Raphson: y = x*e^(2x) - 3')
plt.show()

print("\nNewton-Raphson con x0 = 1.5")
r = newton_raphson(f, df, 1.5, 0.0001)
print("Raiz aproximada =", r)