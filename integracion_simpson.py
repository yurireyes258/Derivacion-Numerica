import numpy as np

# ==========================
# FUNCIONES DE PRUEBA
# ==========================

def f1(x):
    return x**3 - 2*x**2 + 5*x - 1

def f2(x):
    return np.exp(x)

def f3(x):
    return np.sin(x)

# ==========================
# SIMPSON 1/3 COMPUESTO
# ==========================

def simpson_compuesto(f,a,b,n):

    if n % 2 != 0:
        raise ValueError("n debe ser par")

    h = (b-a)/n

    suma = f(a)+f(b)

    for i in range(1,n):

        if i % 2 == 0:
            suma += 2*f(a+i*h)
        else:
            suma += 4*f(a+i*h)

    return (h/3)*suma

# ==========================
# PRUEBAS
# ==========================

a = 0
b = 2
n = 12

funciones = [
    ("Polinomial", f1),
    ("Exponencial", f2),
    ("Trigonométrica", f3)
]

for nombre, f in funciones:

    resultado = simpson_compuesto(f,a,b,n)

    print("\n===================")
    print(nombre)
    print("===================")
    print("Integral =", resultado)