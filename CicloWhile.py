"""Sintaxis de la estructura ciclica while
    while(condicion)
    Accion1
    Accion2
    Accion3
    x menor que 11
"""

x=1
while(x<11):
    print(x)
    x+=1
suma=0
while(True):
    
    numero=int(input("Ingrese un numero para sumar (0 pára terminar)"))
    if numero ==0:
        break
    suma=suma+numero
print("La suma es de:",suma)
