import math

def f(x):
    return math.exp(-x) - x

# Valores iniciales
x_anterior = 0.0   # x_{-1}
x_actual = 1.0     # x_0

tol = 1e-6
max_iter = 20

print("Método de la secante")
print(f"x_-1 = {x_anterior:.6f}, f(x_-1) = {f(x_anterior):.6f}")
print(f"x_0  = {x_actual:.6f}, f(x_0)  = {f(x_actual):.6f}\n")

for i in range(1, max_iter + 1):
    fx_anterior = f(x_anterior)
    fx_actual = f(x_actual)

    x_nuevo = x_actual - fx_actual * (x_anterior - x_actual) / (fx_anterior - fx_actual)
    error = abs(x_nuevo - x_actual)

    print(f"Iteración {i}:")
    print(f"x_{i} = {x_nuevo:.8f}")
    print(f"f(x_{i}) = {f(x_nuevo):.8f}")
    print(f"Error = {error:.8f}\n")

    if error < tol:
        print(f"Raíz aproximada: {x_nuevo:.8f}")
        break

    x_anterior = x_actual
    x_actual = x_nuevo
else:
    print("No convergió en el número máximo de iteraciones.")