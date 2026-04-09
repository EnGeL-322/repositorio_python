import matplotlib.pyplot as plt      
import math  
def f(x):
    return x**3+2*x**2+10*x-20
a=1
b=2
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