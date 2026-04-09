import math

def f1(x):
    return math.exp(x) + math.pow(2.0, -x) + 2 * math.cos(x) - 6
a = -2
b = 4
fa = f1(a)
fb = f1(b)
c = (a * fb - b * fa) / (fb - fa)
tol = 0.0001
i = 0
while abs(f1(c)) > tol:
    c = (a * f1(b) - b * f1(a)) / (f1(b) - f1(a))
    if f1(a) * f1(c) > 0:
        a = c
        b = b
    else:
        a = a
        b = c
    print(i, "\t", a, "\t", b, "\t", c, "\t", f1(c))
    i += 1
print("Solución aproximada =", c)