# Variable para acumular notas
suma = 0

# Solicita 5 notas
for i in range(5):
    nota = float(input("Ingrese una nota: "))

    # Acumula las notas
    suma = suma + nota

# Calcula el promedio
promedio = suma / 5

# Muestra el promedio
print("Promedio:", promedio)

# Verifica si aprobó
if promedio >= 3.0:
    print("Aprobó")
else:
    print("No aprobó")