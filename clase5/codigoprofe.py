
import math

def f(x):
    return x**4 - 3*x**3 + x**2 + x + 1

x0 = 0.5
x1 = -0.5
x2=0
h0=x1-x0
h1=x2-x1
d0=(f(x1))-f(x0)/(x1-x0)
d1=(f(x2)-f(x1))/(x2-x1)

a=(d1-d0)/(h1+h0)
i=3
N=100
tol=0.00001
while i<N:
    b=d1+a*h1
    D=(b**2-4*f(x2)*a)**0.5
    if abs(b-D)<abs(b+D):
      E=b+D
    else:
      E=b-D

    h=-2*f(x2)/E
    x=x2+h

    if abs (h)<tol:
       print(x)
       break
    x0=x1
    x1=x2
    x2= x 

    h0=x1-x0
    h1=x2-x1
    d0=(f(x1))-f(x0)/(x1-x0)
    d1=(f(x2)-f(x1))/(x2-x1)

    a=(d1-d0)/(h1+h0)