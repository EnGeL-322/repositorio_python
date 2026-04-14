import math
import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return math.cos(2*x) - 5*x**3 + 4*x

x = np.linspace(-2, 3, 400)
y = []

for i in x:
    y.append(f(i))

plt.figure()
plt.plot(x, y)
plt.axhline(0)
plt.axvline(0)
plt.grid()
plt.show()

def secante(a, b, tol):
    i = 1
    N = 100

    print("i \t a \t\t\t\t b \t\t x \t\t f(x) \t\t error")

    while i < N:
        fa = f(a)
        fb = f(b)

        if (fb - fa) == 0:
            print("Division entre cero")
            break

        x = b - fb * (b - a) / (fb - fa)
        fx = f(x)
        error = abs(x - b)

        print(i,"\t", a,"\t\t",b,"\t",x,"\t",fx,"\t",error)

        if error < tol:
            print("Raiz aproximada =", x)
            return x

        a = b
        b = x
        i = i + 1

print("\nd) Secante en [-1.5,-1]")
secante(-1.5, -1, 0.0001)

print("\ne) Secante en [0,0.5]")
secante(0, 0.5, 0.0001)

print("\nf) Secante en [0.4,1.2]")
secante(0.4, 1.2, 0.0001)