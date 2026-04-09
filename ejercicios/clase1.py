import math

# Valor exacto de cos(30°)
v_r = math.cos(30 * math.pi / 180)

# Tolerancia para el error
tol = 0.0001
error = 1
suma = 0.0
n = 0

# Convertir 30 grados a radianes
x = 30 * math.pi / 180

# Ciclo para calcular la suma de la serie de Taylor hasta que el error sea menor que la tolerancia
while error > tol:
    # Fórmula corregida de la serie de Taylor para cos(x)
    suma += ((-1)**n) * (x**(2*n)) / math.factorial(2*n)
    
    # Calcular el error
    error = abs(v_r - suma)
    
    # Incrementar n para el siguiente término de la serie
    n += 1
    
    # Imprimir la aproximación de cos(x) en cada paso
    print(f"Termino {n}: Aproximación = {suma}, Error = {error}")

# Resultado final
print(f"Valor aproximado de cos(30°) = {suma}")
print(f"Error final = {error}")