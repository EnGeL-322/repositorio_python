import math


def f1(x):
    return 9*x**2 + 8*x - 2


def df1(x):
    return 18*x + 8


def newton_raphson(f, df, x0, tol=0.0001, max_iter=100):
    for i in range(max_iter):
        fx = f(x0)
        dfx = df(x0)
        
       
        if abs(dfx) < 1e-12:
            print("La derivada es 0, no se puede continuar.")
            return None
        
        
        x1 = x0 - fx / dfx
        error = abs(x1 - x0)
        
       
        print(f"Iteración {i+1}: x = {x1}, f(x) = {fx}, error = {error}")

        
        if error < tol:
            print(f"Raíz encontrada: {x1}")
            return x1
        
        x0 = x1
    
    print("No se alcanzó la convergencia.")
    return None

# d) Ejemplo con valor inicial x0 = -1.5
x0 = -1.5
raiz = newton_raphson(f1, df1, x0)
print("Raíz aproximada:", raiz)

# e) Ejemplo con valor inicial x0 = 0.5
x0 = 0.5
raiz = newton_raphson(f1, df1, x0)
print("Raíz aproximada:", raiz)