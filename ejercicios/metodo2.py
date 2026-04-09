import matplotlib.pyplot as plt      
import math  
def f(x):
    return x**3+4*x**2-10
a=1
b=2
c=(a+b)/2
i=1
tol=0.0001
while f(c)>tol:
    c=(a+b)/2
    if f(a)*f(c)<0:
        a=a
        b=c
    else:
        a=c
        b=b
    
    print(i,"\t",a,"\t",b,"\t",c,f(c))
    i=i+1