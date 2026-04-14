import numpy as np

# a) -2 + 6.2x - 4x^2 + 0.7x^3
coef_a = [0.7, -4, 6.2, -2]
raices_a = np.roots(coef_a)
print("10.a) Raices =", raices_a)

# b) 9.34 - 21.97x + 16.3x^2 - 3.704x^3
coef_b = [-3.704, 16.3, -21.97, 9.34]
raices_b = np.roots(coef_b)
print("10.b) Raices =", raices_b)

# c) x^4 - 3x^3 + 5x^2 - x - 10
coef_c = [1, -3, 5, -1, -10]
raices_c = np.roots(coef_c)
print("10.c) Raices =", raices_c)