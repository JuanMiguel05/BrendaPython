#ciclo for
"""
Sintaxis estructura ciclica for
accion1
accion2
accion3

"""
print("Rango de la forma range (valor final-1)")
i=1
for i in range(10):
    print("5 * ",(i+1),"=",(i*5))
#algoritmo burbuja
juan=[3,1,2,5,4]
for i in range (5):
    
for i in range (4):
    for j in range (4):
        if juan[j]>juan[j+1]:
                aux = juan[j]
                juan[j] = juan[j + 1]
                juan[j + 1] = aux
print("\n")
for i in range (5):
    print(juan [i])
