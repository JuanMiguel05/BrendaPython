respuesta = "si"

while respuesta != "no":
    sumaa = 0
    
    num = int(input("Ingrese el número de calificaciones que desea ingresar: "))
    
    for i in range(num):
        nombre = input("Ingrese el nombre del alumno: ")
        calificacion = int(input(f"Ingresa calificación número {i+1}: "))
        sumaa += calificacion
    
    promedio = sumaa / num
    
    if promedio >= 70:
        print("Estás aprobado")
    else:
        print("Estás reprobado")
    
    respuesta = input("¿Deseas ingresar otra calificación? ").lower()