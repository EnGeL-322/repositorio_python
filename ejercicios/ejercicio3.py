import math
import matplotlib.pyplot as plt

def f_c(x):
    return x**4 - 2*x + 10

x = [-10, -9, -8, -7, -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
y = []

for i in x:
    y.append(f_c(i))

print(x)
print(y)

plt.plot(x, y)
plt.title('f(x) = x^4 - 2x + 10')
plt.show()