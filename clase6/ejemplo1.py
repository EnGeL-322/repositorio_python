import numpy as np


def Quadroot(r, s, r1, r2, i2):
    disc = r**2 + 4 * s
    if disc > 0:
        r1 = (r + np.sqrt(disc)) / 2
        r2 = (r - np.sqrt(disc)) / 2
        i1 = 0
        i2 = 0
    else:
        r1 = r / 2
        r2 = r1
        i1 = np.sqrt(abs(disc)) / 2
        i2 = -i1
    return r1, r2, i1, i2


def bairstow(a, maxit=50, tol=1e-6):
    n = len(a) - 1  
    r = np.zeros(n-1)
    s = np.zeros(n-1)
    b = np.zeros(n)
    c = np.zeros(n)
    iter = 0

    
    if a[0] != 0:
        r = a[1] / a[0]
    else:
        r = 0  

    if a[1] != 0:
        s = a[0] / a[1]
    else:
        s = 0  

    while iter < maxit:
        iter += 1
        b[0] = a[0]
        b[1] = a[1] - r * b[0]

        
        for i in range(2, n):
            b[i] = a[i] - r * b[i-1] - s * b[i-2]

        c[n-1] = b[n-1]
        c[n-2] = b[n-2] - r * c[n-1]

       
        det = c[n-1] * c[n-1] - 4 * b[n-1] * b[n-2]
        
        if det != 0:
            dr = (b[n-2] * c[n-2] - b[n-1] * c[n-1]) / det
            ds = (b[n-1] * b[n-1] - b[n-2] * b[n-2]) / det

            r = r + dr
            s = s + ds

            if abs(dr) < tol and abs(ds) < tol:
                return r, s 
        else:
            r = r + 1
            s = s + 1
            iter = 0

    return None  


a = np.array([1, 0, 0, 1, 1])  
result = bairstow(a)

if result:
    r, s = result
    print(f"Raíces complejas aproximadas: r = {r}, s = {s}")
else:
    print("No se encontró una raíz compleja.")