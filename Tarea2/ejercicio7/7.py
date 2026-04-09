import numpy as np
import matplotlib.pyplot as plt
import math

# =========================================================
# a) Programa para graficar la función y = cos(2x) - 5x^3 + 4x
# =========================================================
def f7(x):
    return math.cos(2*x) - 5*x**3 + 4*x

# Graficar la función en el intervalo de -2 a 3
x_vals = np.linspace(-2, 3, 500)  # Genera 500 puntos entre -2 y 3
y_vals = [f7(x) for x in x_vals]  # Evaluamos la función en cada punto de x

# Crear la gráfica
plt.plot(x_vals, y_vals, label=r'$y = \cos(2x) - 5x^3 + 4x$')
plt.axhline(0, color='black',linewidth=1)  # Línea en y=0 (Eje X)
plt.axvline(0, color='black',linewidth=1)  # Línea en x=0 (Eje Y)
plt.xlabel('x')  # Etiqueta en el eje X
plt.ylabel('y')  # Etiqueta en el eje Y
plt.title('Gráfica de y = cos(2x) - 5x^3 + 4x')  # Título de la gráfica
plt.grid(True)  # Mostrar la cuadrícula
plt.legend()  # Mostrar la leyenda
plt.show()  # Mostrar la gráfica

# =========================================================
# b) Graficar la función en el intervalo [-2, 3], ya hecho en el inciso a
# =========================================================
# Ya hemos graficado la función en el paso anterior.

# =========================================================
# c) Método de la secante para encontrar las raíces de la función y = cos(2x) - 5x^3 + 4x
# Derivada no necesaria para la secante, usaremos dos puntos iniciales.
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
# d) Aproximación de la raíz en el rango a = -2, b = -1.5 con error 0.0001
# =========================================================
x0 = -2
x1 = -1.5
raiz_d = secante(f7, x0, x1)
print("Raíz aproximada en el intervalo [-2, -1.5]:", raiz_d)

# =========================================================
# e) Aproximación de la raíz en el intervalo a = -0.5, b = 0.5 con error 0.0001
# =========================================================
x0 = -0.5
x1 = 0.5
raiz_e = secante(f7, x0, x1)
print("Raíz aproximada en el intervalo [-0.5, 0.5]:", raiz_e)

# =========================================================
# f) Aproximación de la raíz en el intervalo a = 1.6, b = 1.9 con error 0.0001
# =========================================================
x0 = 1.6
x1 = 1.9
raiz_f = secante(f7, x0, x1)
print("Raíz aproximada en el intervalo [1.6, 1.9]:", raiz_f)

# =========================================================
# g) Aproximación de la raíz en el intervalo a = 1, b = 1.5 con error 0.0001
#     Explicación del porqué converge a una raíz fuera de [1, 1.5]
# =========================================================
x0 = 1
x1 = 1.5
raiz_g = secante(f7, x0, x1)
print("Raíz aproximada en el intervalo [1, 1.5]:", raiz_g)

# Explicación: Si la secante no se queda dentro del intervalo [1, 1.5] es porque
# la secante no tiene la propiedad de siempre quedarse dentro del intervalo.
# Puede encontrar una raíz fuera de los puntos iniciales dependiendo de la
# inclinación de la secante y las características de la función.