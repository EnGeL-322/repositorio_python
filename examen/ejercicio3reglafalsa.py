import math
import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return x * math.sin(x)

def regla_falsa(f, a, b, tol=0.0001, max_iter=100):
    fa = f(a)
    fb = f(b)

    if fa * fb > 0:
        print("No hay cambio de signo en el intervalo.")
        return None

    xr_old = None
    print("iter\ta\t\tb\t\txr\t\tf(xr)\t\terror")
    for i in range(1, max_iter + 1):
        xr = b - fb*(a-b)/(fa-fb)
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
x = np.linspace(0, 20, 2000)
y = [f(xi) for xi in x]

plt.figure(figsize=(8,5))
plt.plot(x, y, label='y = x*sen(x)')
plt.axhline(0, linewidth=0.8)
plt.axvline(0, linewidth=0.8)
plt.grid(True)
plt.legend()
plt.title('Metodo de Regla Falsa: y = x*sen(x)')
plt.show()

print("\nRaices visuales aproximadas en [2.5, 10]:")
print("cerca de pi =", math.pi)
print("cerca de 2pi =", 2*math.pi)
print("cerca de 3pi =", 3*math.pi)

print("\nCaso [2.5, 5]")
r1 = regla_falsa(f, 2.5, 5, 0.0001)
print("Raiz aproximada =", r1)

print("\nCaso [5, 7.5]")
r2 = regla_falsa(f, 5, 7.5, 0.0001)
print("Raiz aproximada =", r2)

print("\nCaso [7.7, 10]")
r3 = regla_falsa(f, 7.7, 10, 0.0001)
print("Raiz aproximada =", r3)