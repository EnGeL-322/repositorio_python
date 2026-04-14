import numpy as np
import matplotlib.pyplot as plt

def f(x):
    if abs(x - 0.45) < 1e-12:
        return float("inf")
    return (7*x - 3) / ((x - 0.45)**2)

def biseccion(a, b, tol):
    if abs(a - 0.45) < 1e-12 or abs(b - 0.45) < 1e-12:
        print("Intervalo invalido")
        return None
    
    fa = f(a)
    fb = f(b)

    if fa * fb > 0:
        print("No hay cambio de signo")
        return None

    i = 1
    xr_anterior = 0

    print("BISECCION")
    print("i\t a\t b\t xr\t f(xr)\t error")

    while i <= 100:
        xr = (a + b) / 2

        if abs(xr - 0.45) < 1e-12:
            xr = xr + 1e-6

        fr = f(xr)

        if i == 1:
            error = 0
        else:
            error = abs(xr - xr_anterior)

        print(i, "\t", a, "\t", b, "\t", xr, "\t", fr, "\t", error)

        if abs(fr) < tol or error < tol:
            print("Raiz aproximada =", xr)
            return xr

        fa = f(a)

        if fa * fr < 0:
            b = xr
        else:
            a = xr

        xr_anterior = xr
        i += 1

    return xr

def falsa_posicion(a, b, tol):
    if abs(a - 0.45) < 1e-12 or abs(b - 0.45) < 1e-12:
        print("Intervalo invalido")
        return None

    fa = f(a)
    fb = f(b)

    if fa * fb > 0:
        print("No hay cambio de signo")
        return None

    i = 1
    xr_anterior = 0

    print("FALSA POSICION")
    print("i\t a\t\t b\t\t xr\t\t f(xr)\t\t error")

    while i <= 100:
        fa = f(a)
        fb = f(b)

        xr = b - (fb * (a - b)) / (fa - fb)

        if abs(xr - 0.45) < 1e-12:
            xr = xr + 1e-6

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
        i += 1

    return xr

x1 = np.linspace(0.4, 0.4499, 300)
x2 = np.linspace(0.4501, 0.5, 300)
y1 = [(7*x - 3) / ((x - 0.45)**2) for x in x1]
y2 = [(7*x - 3) / ((x - 0.45)**2) for x in x2]

plt.figure()
plt.plot(x1, y1)
plt.plot(x2, y2)
plt.axhline(0, color="black")
plt.axvline(0, color="black")
plt.ylim(-5000, 5000)
plt.grid()
plt.title("f(x) en [0.4,0.5]")
plt.show()

x3 = np.linspace(0.39, 0.4499, 300)
x4 = np.linspace(0.4501, 0.53, 300)
y3 = [(7*x - 3) / ((x - 0.45)**2) for x in x3]
y4 = [(7*x - 3) / ((x - 0.45)**2) for x in x4]

plt.figure()
plt.plot(x3, y3)
plt.plot(x4, y4)
plt.axhline(0)
plt.axvline(0)
plt.ylim(-5000, 5000)
plt.grid()
plt.title("f(x) en [0.39,0.53]")
plt.show()

print("\nIntervalo [0.4,0.449]")
biseccion(0.4, 0.449, 0.0001)
falsa_posicion(0.4, 0.449, 0.0001)

print("\nIntervalo [0.39,0.449]")
biseccion(0.39, 0.449, 0.0001)
falsa_posicion(0.39, 0.449, 0.0001)

print("\nRaiz exacta =", 3/7)
print("Asintota vertical = 0.45")