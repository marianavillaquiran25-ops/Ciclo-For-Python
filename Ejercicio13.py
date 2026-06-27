# Solicita el primer número
menor = int(input("Ingrese un número: "))

# Solicita los otros 9 números
for i in range(9):
    numero = int(input("Ingrese un número: "))

    # Compara si es menor
    if numero < menor:
        menor = numero

# Muestra el menor
print("El número menor es:", menor)