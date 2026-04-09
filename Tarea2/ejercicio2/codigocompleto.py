import numpy as np
import math
import matplotlib.pyplot as plt

# =========================================================
# FUNCIONES PARA GRAFICAR
# =========================================================
def f1(x):
    return np.sin(x) + x**2

def f2(x):
    return np.sin(x) - x**2

# Graficar f1
def graficar(f, a, b, titulo):
    x_vals = np.linspace(a, b, 500)
    y_vals = f(x_vals)

    plt.plot(x_vals, y_vals, label=titulo)
    plt.axhline(0, color='black',linewidth=1)
    plt.axvline(0, color='black',linewidth=1)
    plt.xlabel('x')
    plt.ylabel('y')
    plt.title(titulo)
    plt.grid(True)
    plt.legend()
    plt.show()

# =========================================================
# METODO DE NEWTON-RAPHSON
# =========================================================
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

# =========================================================
# EJERCICIO 2 - A Y B: GRAFICAR
# =========================================================
graficar(f1, -2, 2, "y = sin(x) + x^2")
graficar(f2, -2, 2, "y = sin(x) - x^2")

# =========================================================
# EJERCICIO 2 - C, D, E: RAICES DE f(x) = sin(x) - x^2
# =========================================================
def df3(x):
    return math.cos(x) - 2*x

# Ejercicio 2 - Encontrar raíz con diferentes valores de x0
x0_1 = 1.3
raiz1 = newton_raphson(f2, df3, x0_1)
x0_2 = -0.5
raiz2 = newton_raphson(f2, df3, x0_2)
