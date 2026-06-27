# Solicita el primer número
mayor = int(input("Ingrese un número: "))

# Solicita los otros 9 números
for i in range(9):
    numero = int(input("Ingrese un número: "))

    # Compara si es mayor
    if numero > mayor:
        mayor = numero

# Muestra el mayor
print("El número mayor es:", mayor)