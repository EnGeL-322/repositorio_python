import matplotlib.pyplot as plt
import math

def g(x):
    return math.sqrt(10/(4+x))
tol = 0.00000001
xo = 1.5
i = 0
N = 10
while i <= N:
    x = g(xo)
    print(i,x,abs(xo - x))
    if abs(x-xo)<tol:
        break
    i = i+1
    xo = x
