import numpy as np
import math
import matplotlib.pyplot as plt

# =========================================================
# a) Graficar la función y = tan(x) - x
# =========================================================
def f5(x):
    return math.tan(x) - x

# Graficar la función en el intervalo de -2 a 2
x_vals = np.linspace(-2, 2, 500)  # Genera 500 puntos entre -2 y 2
y_vals = [f5(x) for x in x_vals]  # Evaluamos la función para cada punto de x

# Crear la gráfica
plt.plot(x_vals, y_vals, label=r'$y = \tan(x) - x$')
plt.axhline(0, color='black',linewidth=1)  # Línea en y=0 (Eje X)
plt.axvline(0, color='black',linewidth=1)  # Línea en x=0 (Eje Y)
plt.xlabel('x')  # Etiqueta en el eje X
plt.ylabel('y')  # Etiqueta en el eje Y
plt.title('Gráfica de y = tan(x) - x')  # Título de la gráfica
plt.grid(True)  # Mostrar la cuadrícula
plt.legend()  # Mostrar la leyenda
plt.show()  # Mostrar la gráfica

# =========================================================
# b) Graficar la función, ya se hizo en el inciso a)
# =========================================================
# Ya hemos graficado la función en el paso a).

# =========================================================
# c) Método de Newton-Raphson para encontrar la raíz de y = tan(x) - x
# Derivada de la función: f'(x) = sec^2(x) - 1
# =========================================================
def df5(x):
    return (1 / math.cos(x))**2 - 1  # Derivada de tan(x) - x

# Método de Newton-Raphson
def newton_raphson(f, df, x0, tol=0.0001, max_iter=100):
    """
    Método de Newton-Raphson para encontrar la raíz de la función f.
    
    :param f: función de la cual encontrar la raíz
    :param df: derivada de la función f
    :param x0: valor inicial
    :param tol: tolerancia para el error
    :param max_iter: número máximo de iteraciones
    :return: raíz aproximada
    """
    for i in range(max_iter):
        fx = f(x0)  # Evaluamos f(x0)
        dfx = df(x0)  # Evaluamos la derivada en x0
        
        # Evitar división por cero en caso de que la derivada sea cero
        if abs(dfx) < 1e-12:
            print("La derivada es 0, no se puede continuar.")
            return None
        
        # Aplicamos la fórmula de Newton-Raphson
        x1 = x0 - fx / dfx
        error = abs(x1 - x0)  # Calculamos el error entre iteraciones
        
        # Imprimir resultados de cada iteración
        print(f"Iteración {i+1}: x = {x1}, f(x) = {fx}, error = {error}")

        # Si el error es menor que la tolerancia, terminamos
        if error < tol:
            print(f"Raíz encontrada: {x1}")
            return x1
        
        x0 = x1  # Actualizamos x0 para la siguiente iteración
    
    print("No se alcanzó la convergencia.")  # Si no converge, indicamos un fallo
    return None

# =========================================================
# d) Salida para un valor aproximado x_n-1 = -1.2
# =========================================================
x0 = -1.2
raiz1 = newton_raphson(f5, df5, x0)  # Ejecutamos el método de Newton-Raphson con x0 = -1.2
print("Raíz aproximada para x0=-1.2:", raiz1)

# =========================================================
# e) Salida para un valor aproximado x_n-1 = 1.2
# =========================================================
x0 = 1.2
raiz2 = newton_raphson(f5, df5, x0)  # Ejecutamos el método de Newton-Raphson con x0 = 1.2
print("Raíz aproximada para x0=1.2:", raiz2)