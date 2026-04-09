import math
def f2(x):
    return x * math.log(x) - 10
a = 1  
b = 5
fa = f2(a)
fb = f2(b)
c = (a * fb - b * fa) / (fb - fa)
tol = 0.0001
i = 0
while abs(f2(c)) > tol:
    c = (a * f2(b) - b * f2(a)) / (f2(b) - f2(a))
    if f2(a) * f2(c) > 0:
        a = c
        b = b
    else:
        a = a
        b = c
    print(i, "\t", a, "\t", b, "\t", c, "\t", f2(c))
    i += 1
print("Solución aproximada =", c)