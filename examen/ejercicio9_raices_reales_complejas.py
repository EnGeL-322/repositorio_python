import numpy as np

# a) x^3 - x^2 + 3x - 2
coef_a = [1, -1, 3, -2]
raices_a = np.roots(coef_a)
print("9.a) Raices =", raices_a)

# b) 2x^4 + 6x^2 + 10
coef_b = [2, 0, 6, 0, 10]
raices_b = np.roots(coef_b)
print("9.b) Raices =", raices_b)

# c) x^4 - 2x^3 + 6x^2 - 8x + 8
coef_c = [1, -2, 6, -8, 8]
raices_c = np.roots(coef_c)
print("9.c) Raices =", raices_c)