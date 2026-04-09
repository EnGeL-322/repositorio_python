def brent(f, a, b, tol=1e-5, max_iter=100):
    
    fa, fb = f(a), f(b)
    if fa * fb >= 0:
        print("Error: La función no cambia de signo en el intervalo.")
        return None

    
    c = a
    fc = fa
    d = e = b - a

    
    for i in range(max_iter):
        
        if abs(fc) < abs(fb):
            a, b, c = b, c, b
            fa, fb, fc = fb, fc, fb

        tol_act = 2 * 1e-10 * abs(b) + tol
        m = 0.5 * (c - b)

       
        if abs(m) <= tol_act or fb == 0:
            print(f"Éxito en {i} iteraciones.")
            return b

       
        if abs(e) >= tol_act and abs(fa) > abs(fb):
            s = fb / fa

            if a == c:
                
                p = 2.0 * m * s
                q = 1.0 - s
            else:
                
                q = fa / fc
                r = fb / fc
                p = s * (2.0 * m * q * (q - r) - (b - a) * (r - 1.0))
                q = (q - 1.0) * (r - 1.0) * (s - 1.0)

            if p > 0:
                q = -q
            p = abs(p)

            
            if 2.0 * p < min(3.0 * m * q - abs(tol_act * q), abs(e * q)):
                e = d
                d = p / q  
            else:
                d = e = m 
        else:
            d = e = m      

    
        a, fa = b, fb
        if abs(d) > tol_act:
            b += d
        else:
            b += tol_act if m > 0 else -tol_act

        fb = f(b)

        if (fb > 0 and fc > 0) or (fb < 0 and fc < 0):
            c, fc = a, fa
            d = e = b - a

    print("El método no convergió.")
    return None



if __name__ == "__main__":
    func = lambda x: (x + 3) * (x - 1)**2 - 10
    raiz = brent(func, 1, 5)
    print(f"La raíz aproximada es: {raiz}")