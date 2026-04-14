import math
import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return 5*math.sin(x) - x

x = np.linspace(-0.5, 10, 400)
y = []

for i in x:
    y.append(f(i))

plt.plot(x, y)
plt.axhline(0)
plt.axvline(0)
plt.grid()
plt.show()

def biseccion(a, b, tol):
    if f(a) * f(b) > 0:
        print("No hay raiz en ese intervalo")
        return None

    i = 1
    xr_anterior = 0

    while i <= 100:
        xr = (a + b) / 2
        fr = f(xr)

        if i == 1:
            error = 0
        else:
            error = abs(xr - xr_anterior)

        print(i, "\t", a, "\t", b, "\t", xr, "\t", fr, "\t", error)

        if abs(fr) < tol or error < tol:
            print("Raiz aproximada =", xr)
            return xr

        if f(a) * fr < 0:
            b = xr
        else:
            a = xr

        xr_anterior = xr
        i = i + 1

print("d) Biseccion en [-0.5,1]")
biseccion(-0.5, 1, 0.0001)
print("\ne) Biseccion en [2,4]")
biseccion(2, 4, 0.0001)
