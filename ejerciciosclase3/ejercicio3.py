import matplotlib.pyplot as plt
import math

def f(x):
    return x**3 + 2*x**2 + 10*x -20
def fd(x):
    return 3*x**2 + 4*x + 10


tol = 1*10e-3
xo = 1
i = 0
N = 40
while i <= N:
    x = xo -(f(xo)/(fd(xo)))
    print(i,x,abs(xo - x))
    if abs(x-xo)<tol:
        break
    i = i+1
    xo = x
