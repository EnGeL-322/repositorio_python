import math
V = 1e6
Q = 1e5
W = 1e6
k = 0.25

def f(c):
    return W - Q*c - k*V*math.sqrt(c)
x = 4
delta = 0.5
i = 1
N = 3

print("i \t x \t\t\t f(x) \t\t\t x_nuevo \t\t error%")

while i <= N:
    fx = f(x)
    fx_delta = f(x + delta*x)

    if (fx_delta - fx) == 0:
        print("Division entre cero")
        break

    x_nuevo = x - (delta*x*fx) / (fx_delta - fx)
    error = abs((x_nuevo - x) / x_nuevo) * 100

    print(i, "\t", x, "\t", fx, "\t", x_nuevo, "\t", error)

    x = x_nuevo
    i = i + 1

print("\nConcentracion aproximada despues de 3 iteraciones =", x)
print("Error relativo porcentual despues de la tercera iteracion =", error, "%")