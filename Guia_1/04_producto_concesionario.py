#Crea una lista vacía 
concesionario = []
#Crear un bucle que se repita  3 veces
for i in range(3):
    # Mostrar número de registro actual
    print(f"\nRegistro del vehículo {i + 1}")
    #Pedir datos del vehiculo
    marca = input("Ingresa la marca del carro: ")
    modelo = input("Ingresa el modelo del carro: ")
    precio = float(input("Ingresa el precio del carro: "))

    #Crea un diccionario temporal 
    vehiculo = {
        "marca": marca,
        "modelo": modelo,
        "precio": precio
    }
    #Agrega el diccionario a la lista 
    concesionario.append(vehiculo)
#Imprimir informe final
print("\n----- INFORME DE VEHÍCULOS REGISTRADOS -----")
#Recorre la lista con un segundo bucle
for auto in concesionario:
    print(f"Vehículo registrado: Marca {auto['marca']}, "
          f"Modelo {auto['modelo']}. "
          f"Precio: ${auto['precio']}")