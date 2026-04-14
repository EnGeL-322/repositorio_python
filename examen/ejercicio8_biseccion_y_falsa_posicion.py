import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return (7*x - 3) / ((x - 0.45)**2)

def biseccion(f, a, b, tol=0.0001, max_iter=100):
    fa = f(a)
    fb = f(b)
    if fa * fb > 0:
        print("No hay cambio de signo.")
        return None

    xr_old = None
    print("BISECCION")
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

def regla_falsa(f, a, b, tol=0.0001, max_iter=100):
    fa = f(a)
    fb = f(b)
    if fa * fb > 0:
        print("No hay cambio de signo.")
        return None

    xr_old = None
    print("FALSA POSICION")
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

# Graficas
for a, b in [(0.4, 0.5), (0.39, 0.53)]:
    x = np.linspace(a, b, 1000)
    y = [f(xi) for xi in x]

    plt.figure(figsize=(8,5))
    plt.plot(x, y, label=f'Intervalo [{a}, {b}]')
    plt.axhline(0, linewidth=0.8)
    plt.axvline(0, linewidth=0.8)
    plt.ylim(-5000, 5000)
    plt.grid(True)
    plt.legend()
    plt.title('f(x) = (7x - 3)/(x - 0.45)^2')
    plt.show()

    print(f"\nIntervalo [{a}, {b}]")
    rb = biseccion(f, a, b, 0.0001)
    print("Raiz por biseccion =", rb)

    rf = regla_falsa(f, a, b, 0.0001)
    print("Raiz por falsa posicion =", rf)

print("\nRaiz real =", 3/7)
print("Hay discontinuidad en x = 0.45")