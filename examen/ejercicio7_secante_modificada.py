import math

V = 1e6
Q = 1e5
W = 1e6
k = 0.25

def f(c):
    return W - Q*c - k*V*math.sqrt(c)

def secante_modificada(f, x0, delta=0.5, iteraciones=3):
    print("iter\tx\t\tf(x)\t\terror%")
    x = x0

    for i in range(1, iteraciones + 1):
        fx = f(x)
        den = f(x + delta*x) - fx

        if den == 0:
            print("Denominador cero.")
            return None

        x_new = x - (delta*x*fx)/den
        error = abs((x_new - x)/x_new) * 100

        print(f"{i}\t{x_new:.8f}\t{f(x_new):.8f}\t{error:.8f}")
        x = x_new

    return x

c_aprox = secante_modificada(f, 4, 0.5, 3)
print("\nConcentracion aproximada =", c_aprox)