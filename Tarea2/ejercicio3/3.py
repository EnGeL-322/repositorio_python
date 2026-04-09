import numpy as np
import math
import matplotlib.pyplot as plt

# =========================================================
# a) Programa para graficar la función y = sin(x) + x^2
# =========================================================
def f1(x):
    return np.sin(x) + x**2

# Función para graficar
def graficar(f, a, b, titulo):
    x_vals = np.linspace(a, b, 500)  # Genera 500 puntos entre a y b
    y_vals = f(x_vals)

    plt.plot(x_vals, y_vals, label=titulo)
    plt.axhline(0, color='black', linewidth=1)  # Eje X
    plt.axvline(0, color='black', linewidth=1)  # Eje Y
    plt.xlabel('x')
    plt.ylabel('y')
    plt.title(titulo)
    plt.grid(True)
    plt.legend()
    plt.show()

# Graficar la función y = sin(x) + x^2 en el intervalo de -2 a 2
graficar(f1, -2, 2, "y = sin(x) + x^2")

# =========================================================
# b) Graficar la función y = sin(x) - x^2
# =========================================================
def f2(x):
    return np.sin(x) - x**2

# Graficar la función y = sin(x) - x^2 en el intervalo de -2 a 2
graficar(f2, -2, 2, "y = sin(x) - x^2")

# =========================================================
# c) Método de Newton-Raphson para encontrar la raíz de y = sin(x) - x^2
# Derivada de la función: f'(x) = cos(x) - 2x
# =========================================================
def f3(x):
    return math.sin(x) - x**2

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

# =========================================================
# d) Salida para un valor aproximado x_n-1 = 1.3 con error = 0.0001
# =========================================================
print("\nResultado para x0 = 1.3:")
x0 = 1.3
raiz1 = newton_raphson(f3, df3, x0)
print("Raíz aproximada:", raiz1)

# =========================================================
# e) Salida para un valor aproximado x_n-1 = -0.5 con error = 0.0001
# =========================================================
print("\nResultado para x0 = -0.5:")
x0 = -0.5
raiz2 = newton_raphson(f3, df3, x0)
print("Raíz aproximada:", raiz2)