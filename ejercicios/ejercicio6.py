import matplotlib.pyplot as plt      
import math  
def f(x):
    return math.exp(x)+math.pow(2.0,-1*x)+2*math.cos(x)-6
a=-2
b=4
fa=f(a)
fb=f(b)
c=(a*fb-b*fa)/(fb-fa)
tol=0.0001
i=0
while abs(f(c))>tol:
    c=(a*f(b)-b*f(a))/(f(b)-f(a))
    if f(a)*f(c)>0:
        a=c
        b=b
    else:
        a=a
        b=c
    print(i,"\t",a,"\t",b,"\t",c,"\t",f(c))
    i=i+1
print("Solucion aproximado = ", c)