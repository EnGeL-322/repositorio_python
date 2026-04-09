import math
import matplotlib.pyplot as plt

def f_b(x):
    return math.exp(x**2) + x - 1000

x = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
y = []

for i in x:
    y.append(f_b(i))

print(x)
print(y)

plt.plot(x, y)
plt.title('f(x) = e^(x^2) + x - 1000')
plt.show()