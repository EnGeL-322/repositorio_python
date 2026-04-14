import math

g = 9.8
c = 15
t = 9
v = 35

def f(m):
    return (g*m/c) * (1 - math.exp(-(c/m)*t)) - v

xl = 50
xu = 60
es = 0.1
iter = 0
imax = 100
xr = 0
ea = 100

fl = f(xl)

print("iter \t xl \t\t xu \t\t xr \t\t f(xr) \t\t ea%")

while True:
    xrold = xr
    xr = xu - f(xu) * (xl - xu) / (f(xl) - f(xu))
    fr = f(xr)

    iter = iter + 1

    if xr != 0:
        ea = abs((xr - xrold) / xr) * 100

    test = fl * fr

    print(iter, "\t", xl, "\t", xu, "\t", xr, "\t", fr, "\t", ea)

    if test < 0:
        xu = xr
    elif test > 0:
        xl = xr
        fl = fr
    else:
        ea = 0

    if ea < es or iter >= imax:
        break

print("\nMasa aproximada =", xr, "kg")