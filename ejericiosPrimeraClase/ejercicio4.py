import math

def f4(x):
    return math.sin(x) - (1 / math.sin(x)) + 1
a = 1
b = 2
fa = f4(a)
fb = f4(b)
c = (a * fb - b * fa) / (fb - fa)
tol = 0.0001
i = 0
while abs(f4(c)) > tol:
    c = (a * f4(b) - b * f4(a)) / (f4(b) - f4(a))
    if f4(a) * f4(c) > 0:
        a = c
        b = b
    else:
        a = a
        b = c
    print(i, "\t", a, "\t", b, "\t", c, "\t", f4(c))
    i += 1
print("Solución aproximada =", c)