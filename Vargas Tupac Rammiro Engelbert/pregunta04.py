import math
import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return x * math.exp(2*x) - 3

def df(x):
    return math.exp(2*x) * (1 + 2*x)

x = np.linspace(-1, 2, 400)
y = []

for i in x:
    y.append(f(i))

plt.figure()
plt.plot(x, y)
plt.axhline(0)
plt.axvline(0)
plt.grid()
plt.show()

x0 = 1.5
i = 1
N = 100
tol = 0.0001

print("i \t x0 \t\t f(x0) \t\t df(x0) \t x1 \t\t error")

while i < N:
    fx = f(x0)
    dfx = df(x0)

    if dfx == 0:
        print("Derivada igual a cero")
        break

    x1 = x0 - fx / dfx
    error = abs(x1 - x0)
   
    print(i, "\t", x0, "\t", fx, "\t", dfx, "\t", x1, "\t", error)

    if error < tol:
        print("Raiz aproximada =", x1)
        break

    x0 = x1
    i = i + 1