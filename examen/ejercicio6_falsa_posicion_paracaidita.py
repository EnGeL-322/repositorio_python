import math

g = 9.8
c = 15
t = 9
v_obj = 35

def f(m):
    return (g*m/c) * (1 - math.exp(-(c/m)*t)) - v_obj

def regla_falsa(f, a, b, es=0.1, max_iter=200):
    fa = f(a)
    fb = f(b)

    if fa * fb > 0:
        print("No hay cambio de signo.")
        return None

    xr_old = None
    print("iter\ta\t\tb\t\txr\t\tf(xr)\t\tea%")

    for i in range(1, max_iter + 1):
        xr = b - fb*(a-b)/(fa-fb)
        fr = f(xr)

        if xr_old is None:
            ea = 100
        else:
            ea = abs((xr - xr_old)/xr) * 100

        print(f"{i}\t{a:.6f}\t{b:.6f}\t{xr:.6f}\t{fr:.6f}\t{ea:.6f}")

        if ea < es or abs(fr) < 1e-12:
            return xr

        if fa * fr < 0:
            b = xr
            fb = fr
        else:
            a = xr
            fa = fr

        xr_old = xr

    return xr

m = regla_falsa(f, 1, 100, es=0.1)
print("\nMasa aproximada =", m, "kg")