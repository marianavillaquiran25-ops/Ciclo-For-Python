# Variable para acumular la suma
suma = 0

# Solicita 5 números
for i in range(5):
    numero = int(input("Ingrese un número: "))

    # Acumula los números
    suma = suma + numero

# Calcula el promedio
promedio = suma / 5

# Muestra el promedio
print("El promedio es:", promedio)