import math
import numpy as np
import matplotlib.pyplot as plt

def f1(x):
    return 3*x**2 - 8*x + 2

print("PREGUNTA 01.a")
x = 0

while x <= 3:
    y = f1(x)
    print("x =", x, " y =", y)
    x = x + 0.25

x = np.linspace(0, 3, 100)
y = 3*x**2 - 8*x + 2

plt.plot(x, y)
plt.axhline(0)
plt.axvline(0)
plt.grid()
plt.show()

a = 3
b = -8
c = 2

x1 = (-b + math.sqrt(b**2 - 4*a*c)) / (2*a)
x2 = (-b - math.sqrt(b**2 - 4*a*c)) / (2*a)

print("Raiz 1 =", x1)
print("Raiz 2 =", x2)


print("\nPREGUNTA b")
def f2(x):
    return x**3 - x**2 - 2*x
x = -1.5
while x <= 2.5:
    y = f2(x)
    print("x =", round(x, 2), " y =", y)
    x = x + 0.25

x = np.linspace(-1.5, 2.5, 100)
y = x**3 - x**2 - 2*x

plt.plot(x, y)
plt.axhline(0)
plt.axvline(0)
plt.grid()
plt.show()

print("Raices de la funcion:")
print("x = -1")
print("x = 0")
print("x = 2")