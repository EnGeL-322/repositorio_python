import numpy as np
import matplotlib.pyplot as plt
import math

# =========================================================
# a) Elaborar un programa para graficar la función y = √(5x^2 + 6x - x^3)
# =========================================================
def f9(x):
    # Calculamos el valor dentro de la raíz cuadrada
    radicando = 5*x**2 + 6*x - x**3
    if radicando < 0:
        return float('nan')  # Devolver NaN si el radicando es negativo
    return math.sqrt(radicando)

# Graficar la función en el intervalo 0 <= x <= 2.5
x_vals = np.linspace(0, 2.5, 500)  # Genera 500 puntos entre 0 y 2.5
y_vals = [f9(x) for x in x_vals]  # Evaluamos la función en cada punto de x

# Crear la gráfica
plt.plot(x_vals, y_vals, label=r'$y = \sqrt{5x^2 + 6x - x^3}$')
plt.axhline(0, color='black',linewidth=1)  # Línea en y=0 (Eje X)
plt.axvline(0, color='black',linewidth=1)  # Línea en x=0 (Eje Y)
plt.xlabel('x')  # Etiqueta en el eje X
plt.ylabel('y')  # Etiqueta en el eje Y
plt.title(r'Gráfica de $y = \sqrt{5x^2 + 6x - x^3}$')  # Título de la gráfica
plt.grid(True)  # Mostrar la cuadrícula
plt.legend()  # Mostrar la leyenda
plt.show()  # Mostrar la gráfica

# =========================================================
# b) Graficar la función en el intervalo 0 <= x <= 2.5
# =========================================================
# Ya se ha realizado la gráfica en el inciso a).

# =========================================================
# c) Método de la secante para encontrar las raíces de la función y = √(5x^2 + 6x - x^3)
# Derivada no es necesaria para la secante, usaremos dos puntos iniciales.
# =========================================================
def secante(f, x0, x1, tol=0.0001, max_iter=100):
    """
    Método de la secante para encontrar la raíz de la función f.
    
    :param f: función de la cual encontrar la raíz
    :param x0: primer valor inicial
    :param x1: segundo valor inicial
    :param tol: tolerancia para el error
    :param max_iter: número máximo de iteraciones
    :return: raíz aproximada
    """
    for i in range(max_iter):
        fx0 = f(x0)
        fx1 = f(x1)
        
        # Verificar si los valores de f(x0) o f(x1) son NaN
        if math.isnan(fx0) or math.isnan(fx1):
            print(f"Valor no válido en la iteración {i+1}: x0 = {x0}, x1 = {x1}")
            return None
        
        # Evitar división por cero
        if abs(fx1 - fx0) < 1e-12:
            print("División por cero, no se puede continuar.")
            return None
        
        # Aplicar la fórmula de la secante
        x2 = x1 - fx1 * (x1 - x0) / (fx1 - fx0)
        error = abs(x2 - x1)
        
        # Imprimir resultados de cada iteración
        print(f"Iteración {i+1}: x0 = {x0}, x1 = {x1}, f(x1) = {fx1}, error = {error}")

        # Si el error es menor que la tolerancia, terminamos
        if error < tol:
            print(f"Raíz encontrada: {x2}")
            return x2
        
        x0 = x1  # Actualizamos x0 para la siguiente iteración
        x1 = x2  # Actualizamos x1 para la siguiente iteración
    
    print("No se alcanzó la convergencia.")  # Si no converge, indicamos un fallo
    return None

# =========================================================
# d) Calcular la raíz aproximada con los puntos iniciales a = 1.8, b = 2
# =========================================================
x0 = 1.8
x1 = 2
raiz_d = secante(f9, x0, x1)
print("Raíz aproximada en el intervalo [1.8, 2]:", raiz_d)

# =========================================================
# e) Aproximación de la raíz en el intervalo a = 0.25, b = 0.5 con error 0.0001
# =========================================================
x0 = 0.25
x1 = 0.5
raiz_e = secante(f9, x0, x1)
print("Raíz aproximada en el intervalo [0.25, 0.5]:", raiz_e)

# =========================================================
# f) Aproximación de la raíz en el intervalo a = 0.4, b = 1.2 con error 0.0001
# =========================================================
x0 = 0.4
x1 = 1.2
raiz_f = secante(f9, x0, x1)
print("Raíz aproximada en el intervalo [0.4, 1.2]:", raiz_f)