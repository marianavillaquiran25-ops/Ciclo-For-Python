# Variable para acumular el total
total = 0

# Solicita 5 precios
for i in range(5):
    precio = float(input("Ingrese el precio del producto: "))

    # Acumula el valor de cada producto
    total = total + precio

# Muestra el total de la compra
print("Total a pagar:", total)