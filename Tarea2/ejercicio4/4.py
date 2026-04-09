import numpy as np
import matplotlib.pyplot as plt
import math

# =========================================================
# a) Graficar la función y = x * e^(2x) - 3
# =========================================================
def f4(x):
    return x * math.exp(2*x) - 3

# Crear un rango de valores de x
x_vals = np.linspace(0, 2, 500)  # Rango de -2 a 2 para la gráfica
y_vals = [f4(x) for x in x_vals]

# Graficar la función
plt.plot(x_vals, y_vals, label=r'$y = x e^{2x} - 3$')
plt.axhline(0, color='black', linewidth=1)  # Línea en y=0 (Eje X)
plt.axvline(0, color='black', linewidth=1)  # Línea en x=0 (Eje Y)
plt.xlabel('x')
plt.ylabel('y')
plt.title('Gráfica de y = x e^{2x} - 3')
plt.grid(True)
plt.legend()
plt.show()

# =========================================================
# b) Graficar la función, ya lo hicimos en el inciso anterior.
# =========================================================
# La gráfica ya se generó en el paso anterior con el código de la parte a).

# =========================================================
# c) Método de Newton-Raphson para encontrar la raíz de y = x * e^(2x) - 3
# =========================================================

# Derivada de la función: f'(x) = e^(2x)(1 + 2x)
def df4(x):
    return math.exp(2*x) * (1 + 2*x)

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
# d) Encontrar la raíz con un valor inicial x0 = 1.5
# =========================================================

# Encontramos la raíz de la función con un valor inicial de x0 = 1.5
print("la función con un valor inicial de x0 = 1.5")
x0 = 1.5
raiz = newton_raphson(f4, df4, x0)
print("Raíz aproximada:", raiz)