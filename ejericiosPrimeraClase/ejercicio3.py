import math

def f3(x):
    return math.exp(x) + x**3 + 2*x**2 + 10*x - 20
a = 1
b = 3
fa = f3(a)
fb = f3(b)
c = (a * fb - b * fa) / (fb - fa)
tol = 0.0001
i = 0
while abs(f3(c)) > tol:
    c = (a * f3(b) - b * f3(a)) / (f3(b) - f3(a))
    if f3(a) * f3(c) > 0:
        a = c
        b = b
    else:
        a = a
        b = c
    print(i, "\t", a, "\t", b, "\t", c, "\t", f3(c))
    i += 1
print("Solución aproximada =", c)