import math

def f(x):
    return 1/(x**6) + 35/(x**3) + 216

def df(x):
    return -6/(x**7) - 105/(x**4)

def newton_raphson(x0, tol=1e-6, max_iter=100):
    print("i\tx(i-1)\t\t\tx(i)\t\t\t|x(i)-x(i-1)|\t\tf(x(i))")
    
    i = 1
    while i <= max_iter:
        x1 = x0 - f(x0)/df(x0)
        error = abs(x1 - x0)

        print(i, "\t", x0, "\t", x1, "\t", error, "\t", f(x1))

        if error < tol:
            print("\nSalida final:")
            print("Raiz aproximada =", x1)
            return x1

        x0 = x1
        i += 1

    print("El metodo fallo")
    return None

# inciso h
raiz = newton_raphson(-0.7, 0.000001)

if raiz is not None:
    if abs(raiz + 0.5) < 1e-5:
        print("Se encontro la raiz x = -0.5")
    elif abs(raiz + 1/3) < 1e-5:
        print("Se encontro la raiz x = -0.333333...")