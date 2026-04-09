import math
import matplotlib.pyplot as plt

def f_a(x):
    return x**2 - 4 + math.log(3*x) + 5 * math.sin(x)

x = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
y = []

for i in x:
    y.append(f_a(i))

print(x)
print(y)

plt.plot(x, y)
plt.title('f(x) = x^2 - 4 + ln(3x) + 5sin(x)')
plt.show()