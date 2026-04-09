import matplotlib.pyplot as plt
import math


def f(x):
    return x**3 + 4*x**2 - 10

a = 1
b = 2
tol = 0.0001
c = (a + b) / 2
i = 1


print("Iteración", "\t", "a", "\t", "b", "\t", "c", "\t", "f(c)")
while abs(f(c)) > tol:
    c = (a + b) / 2
   
    print(i, "\t", round(a, 6), "\t", round(b, 6), "\t", round(c, 6), "\t", round(f(c), 6))
    
    if f(a) * f(c) < 0:
        b = c  
    else:
        a = c 
    
    i += 1  

# Mostrar la raíz aproximada
print("\nLa raíz aproximada es:", round(c, 6))