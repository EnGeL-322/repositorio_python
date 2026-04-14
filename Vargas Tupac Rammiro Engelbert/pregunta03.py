import math
import numpy as np
import matplotlib.pyplot as plt


def f(x):
    return x * math.sin(x)

x = np.linspace(0, 20, 400)
y = []

for i in x:
    y.append(f(i))

plt.figure()
plt.plot(x, y)
plt.axhline(0)
plt.axvline(0)
plt.grid()
plt.show()

x2 = np.linspace(2.5, 10, 400)
y2 = []


for i in x2:
    y2.append(f(i))

plt.figure()
plt.plot(x2, y2)
plt.axhline(0)
plt.axvline(0)
plt.grid()
plt.show()

print("Aproximacion visual de raices en [2.5,10]")
print("π =", math.pi)
print("2π =", 2*math.pi)
print("3π =", 3*math.pi)


print("c) y = x*sen(x))")
def regla_falsa(a, b, tol):
    if f(a) * f(b) > 0:
        print("No hay raiz en ese intervalo")
        return None

    i = 1
    xr_anterior = 0
    print("i \t a \t\t b \t\t xr \t\t f(xr) \t\t\t error")

    while i <= 100:
        fa = f(a)
        fb = f(b)

        xr = b - (fb * (a - b)) / (fa - fb)
        fr = f(xr)

        if i == 1:
            error = 0
        else:
            error = abs(xr - xr_anterior)

        print(i, "\t", a, "\t\t", b, "\t", xr, "\t", fr, "\t", error)

        if abs(fr) < tol or error < tol:
            print("Raiz aproximada =", xr)
            return xr

        if fa * fr < 0:
            b = xr
        else:
            a = xr

        xr_anterior = xr
        i = i + 1


print("\nd) [2.5,5]")
regla_falsa(2.5, 5, 0.0001)

print("\ne) [5,7.5]")
regla_falsa(5, 7.5, 0.0001)

print("\nf) [7.7,10]")
regla_falsa(7.7, 10, 0.0001)