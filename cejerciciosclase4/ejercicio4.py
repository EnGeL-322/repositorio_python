import math

def brent(func, a, b, tol=1e-10, max_iter=100):
    fa = func(a)
    fb = func(b)

    if fa * fb > 0:
        raise ValueError("El intervalo no encierra una raíz.")

    c = a
    fc = fa
    d = e = b - a

    for _ in range(max_iter):
        if fb == 0:
            return b

        if fa * fb > 0:
            a = c
            fa = fc
            d = e = b - a

        if abs(fa) < abs(fb):
            c, b = b, a
            a = c
            fc, fb = fb, fa
            fa = fc

        tol1 = 2 * 1e-15 * abs(b) + 0.5 * tol
        xm = 0.5 * (a - b)

        if abs(xm) <= tol1 or fb == 0:
            return b

        if abs(e) >= tol1 and abs(fc) > abs(fb):
            s = fb / fc
            if a == c:
                p = 2 * xm * s
                q = 1 - s
            else:
                q = fc / fa
                r = fb / fa
                p = s * (2 * xm * q * (q - r) - (b - c) * (r - 1))
                q = (q - 1) * (r - 1) * (s - 1)

            if p > 0:
                q = -q
            p = abs(p)

            if 2 * p < min(3 * xm * q - abs(tol1 * q), abs(e * q)):
                e = d
                d = p / q
            else:
                d = xm
                e = d
        else:
            d = xm
            e = d

        c = b
        fc = fb

        if abs(d) > tol1:
            b += d
        else:
            b += tol1 if xm >= 0 else -tol1

        fb = func(b)

    raise RuntimeError("No convergió")

func = lambda x: math.log(x) + x**2 - 3

raiz = brent(func, 1, 2)
print("Raíz aproximada:", raiz) 