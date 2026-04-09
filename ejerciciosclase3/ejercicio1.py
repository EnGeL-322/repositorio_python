import matplotlib.pyplot as plt
import math

def g(x):
    return x-(x**3+4*x**2-10)/(3*x**2+8*x)
tol = 0.0001
xo = 1.5
i = 0
N = 10
while i <= N:
    x = g(xo)
    print(i,x,abs(x - xo))
    if abs(x-xo)<tol:
        break
    i = i+1
    xo = x
