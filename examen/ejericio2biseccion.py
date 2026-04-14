import math
import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return 5*math.sin(x) - x

def biseccion(f, a, b, tol=0.0001, max_iter=100):
    fa = f(a)
    fb = f(b)

    if fa * fb > 0:
        print("No hay cambio de signo en el intervalo.")
        return None

    xr_old = None
    print("iter\ta\t\tb\t\txr\t\tf(xr)\t\terror")
    for i in range(1, max_iter + 1):
        xr = (a + b) / 2
        fr = f(xr)
        error = abs(xr - xr_old) if xr_old is not None else 0

        print(f"{i}\t{a:.6f}\t{b:.6f}\t{xr:.6f}\t{fr:.6f}\t{error:.6f}")

        if abs(fr) < tol or (xr_old is not None and error < tol):
            return xr

        if fa * fr < 0:
            b = xr
            fb = fr
        else:
            a = xr
            fa = fr

        xr_old = xr

    return xr

# Grafica
x = np.linspace(-0.5, 10, 1000)
y = [f(xi) for xi in x]

plt.figure(figsize=(8,5))
plt.plot(x, y, label='y = 5sen(x) - x')
plt.axhline(0, linewidth=0.8)
plt.axvline(0, linewidth=0.8)
plt.grid(True)
plt.legend()
plt.title('Metodo de Biseccion: y = 5sen(x) - x')
plt.show()

# Caso 1
print("\nRaiz en [-0.5, 1]")
r1 = biseccion(f, -0.5, 1, 0.0001)
print("Raiz aproximada =", r1)

# Caso 2
print("\nRaiz en [2, 4]")
r2 = biseccion(f, 2, 4, 0.0001)
print("Raiz aproximada =", r2)