# Contador de positivos
positivos = 0

# Solicita 5 números
for i in range(5):
    numero = int(input("Ingrese un número: "))

    # Verifica si es positivo
    if numero > 0:
        positivos = positivos + 1

# Muestra la cantidad de positivos
print("Cantidad de positivos:", positivos)