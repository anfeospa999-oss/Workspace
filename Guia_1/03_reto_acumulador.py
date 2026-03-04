a = 0
for i in range(1, 6):
    precio = float(input(f"Ingrese el precio del producto {i}. "))
    a += precio 
print(f"Total de la compra: {a}")
