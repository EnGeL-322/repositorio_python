import math
import matplotlib.pyplot as plt

def f_d(x):
    return 4 * (x - 2)**(1/3) + math.sin(3*x)

x = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
y = []

for i in x:
    y.append(f_d(i))

print(x)
print(y)

plt.plot(x, y)
plt.title('f(x) = 4(x - 2)^(1/3) + sin(3x)')
plt.show()