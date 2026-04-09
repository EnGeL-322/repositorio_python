import math

# Función f(x) = sin(x) - x^2
def f3(x):
    return math.sin(x) - x**2

# Derivada de la función
def df3(x):
    return math.cos(x) - 2*x

# Método de Newton-Raphson
def newton_raphson(f, df, x0, tol=0.0001, max_iter=100):
    for i in range(max_iter):
        fx = f(x0)
        dfx = df(x0)
        
        # Evitar división por cero
        if abs(dfx) < 1e-12:
            print("La derivada es 0, no se puede continuar.")
            return None
        
        # Aplicar la fórmula de Newton-Raphson
        x1 = x0 - fx / dfx
        error = abs(x1 - x0)
        
        # Imprimir resultados
        print(f"Iteración {i+1}: x = {x1}, f(x) = {fx}, error = {error}")

        # Si el error es menor que la tolerancia, terminamos
        if error < tol:
            print(f"Raíz encontrada: {x1}")
            return x1
        
        x0 = x1
    
    print("No se alcanzó la convergencia.")
    return None

# Ejemplo con valor inicial x0 = 1.3
x0 = 1.3
raiz1 = newton_raphson(f3, df3, x0)
print("Raíz aproximada para x0=1.3:", raiz1)

# Ejemplo con valor inicial x0 = -0.5
x0 = -0.5
raiz2 = newton_raphson(f3, df3, x0)
print("Raíz aproximada para x0=-0.5:", raiz2)