import math
import cmath

def f(x):
    return x**3 - x**2 + 3*x - 2

def muller(x0, x1, x2, tol):
    i = 1
    N = 100

    while i < N:
        h0 = x1 - x0
        h1 = x2 - x1

        d0 = (f(x1) - f(x0)) / h0
        d1 = (f(x2) - f(x1)) / h1

        a = (d1 - d0) / (h1 + h0)
        b = a*h1 + d1
        c = f(x2)

        D = cmath.sqrt(b**2 - 4*a*c)

        if abs(b - D) < abs(b + D):
            E = b + D
        else:
            E = b - D

        h = -2*c / E
        x3 = x2 + h

        print(i, "\t", x3)

        if abs(h) < tol:
            return x3

        x0 = x1
        x1 = x2
        x2 = x3
        i += 1

    return x3

print("9.a)")
r1 = muller(0, 1, 2, 0.00001)
print("Raiz =", r1)

def f(x):
    return 2*x**4 + 6*x**2 + 10

print("\n9.b)")
r2 = muller(0, 1, 2, 0.00001)
print("Raiz =", r2)

def f(x):
    return x**4 - 2*x**3 + 6*x**2 - 8*x + 8

print("\n9.c)")
r3 = muller(0, 1, 2, 0.00001)
print("Raiz =", r3)