import math
import numpy as np
import matplotlib.pyplot as plt

# ==============================
# 1.a) y = 3x^2 - 8x + 2
# ==============================
def f1(x):
    return 3*x**2 - 8*x + 2

x1 = np.linspace(0, 3, 13)
y1 = [f1(x) for x in x1]

print("TABLA: y = 3x^2 - 8x + 2")
print("x\t\ty")
for x, y in zip(x1, y1):
    print(f"{x:.4f}\t\t{y:.6f}")

plt.figure(figsize=(8,5))
plt.plot(x1, y1, marker='o', label='y = 3x^2 - 8x + 2')
plt.axhline(0, linewidth=0.8)
plt.axvline(0, linewidth=0.8)
plt.grid(True)
plt.legend()
plt.title("y = 3x^2 - 8x + 2")
plt.show()

a, b, c = 3, -8, 2
disc = b**2 - 4*a*c
x_1 = (-b + math.sqrt(disc)) / (2*a)
x_2 = (-b - math.sqrt(disc)) / (2*a)

print("\nRaices de y = 3x^2 - 8x + 2")
print("x1 =", x_1)
print("x2 =", x_2)

# ==============================
# 1.b) y = x^3 - x^2 - 2x
# ==============================
def f2(x):
    return x**3 - x**2 - 2*x

x2 = np.linspace(-1.5, 2.5, 17)
y2 = [f2(x) for x in x2]

print("\nTABLA: y = x^3 - x^2 - 2x")
print("x\t\ty")
for x, y in zip(x2, y2):
    print(f"{x:.4f}\t\t{y:.6f}")

plt.figure(figsize=(8,5))
plt.plot(x2, y2, marker='o', label='y = x^3 - x^2 - 2x')
plt.axhline(0, linewidth=0.8)
plt.axvline(0, linewidth=0.8)
plt.grid(True)
plt.legend()
plt.title("y = x^3 - x^2 - 2x")
plt.show()

print("\nRaices de y = x^3 - x^2 - 2x")
print("x = -1, 0, 2")