# Variable para acumular la suma
suma = 0

# Solicita 5 números
for i in range(5):
    numero = int(input("Ingrese un número: "))

    # Suma cada número ingresado
    suma = suma + numero

# Muestra la suma total
print("La suma total es:", suma)