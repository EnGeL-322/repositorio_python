import math
import cmath

def bairstow(a, r, s, tol=0.00001, max_iter=100):
    n = len(a) - 1
    raices = []

    while n >= 3:
        for k in range(max_iter):
            b = [0] * (n + 1)
            c = [0] * (n + 1)
            b[n] = a[n]
            b[n - 1] = a[n - 1] + r * b[n]

            for i in range(n - 2, -1, -1):
                b[i] = a[i] + r * b[i + 1] + s * b[i + 2]

            c[n] = b[n]
            c[n - 1] = b[n - 1] + r * c[n]

            for i in range(n - 2, 0, -1):
                c[i] = b[i] + r * c[i + 1] + s * c[i + 2]

            det = c[2] * c[2] - c[3] * c[1]

            if abs(det) < 1e-12:
                r = r + 1
                s = s + 1
                continue

            dr = (-b[1] * c[2] + b[0] * c[3]) / det
            ds = (-b[0] * c[2] + b[1] * c[1]) / det

            r = r + dr
            s = s + ds

            if abs(dr) < tol and abs(ds) < tol:
                break

        disc = r * r + 4 * s
        x1 = (r + cmath.sqrt(disc)) / 2
        x2 = (r - cmath.sqrt(disc)) / 2

        raices.append(x1)
        raices.append(x2)

        a = b[2:]
        n = len(a) - 1

    if n == 2:
        A = a[2]
        B = a[1]
        C = a[0]
        disc = B * B - 4 * A * C
        x1 = (-B + cmath.sqrt(disc)) / (2 * A)
        x2 = (-B - cmath.sqrt(disc)) / (2 * A)
        raices.append(x1)
        raices.append(x2)

    elif n == 1:
        x = -a[0] / a[1]
        raices.append(x)

    return raices

print("10.a)")
a = [-2, 6.2, -4, 0.7]
raices = bairstow(a, 1, 1)
for i in range(len(raices)):
    print("Raiz", i + 1, "=", raices[i])

print("\n10.b)")
a = [9.34, -21.97, 16.3, -3.704]
raices = bairstow(a, 1, 1)
for i in range(len(raices)):
    print("Raiz", i + 1, "=", raices[i])

print("\n10.c)")
a = [-10, -1, 5, -3, 1]
raices = bairstow(a, 1, 1)
for i in range(len(raices)):
    print("Raiz", i + 1, "=", raices[i])