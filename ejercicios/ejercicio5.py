import math
import matplotlib.pyplot as plt

def f_e(x):
    return (1/math.sqrt(2)) * math.exp(-x**2 / 2)

x = [-10, -9, -8, -7, -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
y = []

for i in x:
    y.append(f_e(i))

print(x)
print(y)

plt.plot(x, y)
plt.title('f(x) = (1/raiz(2)) * e^(-x^2/2)')
plt.show()