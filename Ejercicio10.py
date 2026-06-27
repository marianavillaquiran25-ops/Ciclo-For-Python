# Contador de números pares
pares = 0

# Solicita 5 números
for i in range(5):
    numero = int(input("Ingrese un número: "))

    # Verifica si es par
    if numero % 2 == 0:
        pares = pares + 1

# Muestra la cantidad de pares
print("Cantidad de pares:", pares)