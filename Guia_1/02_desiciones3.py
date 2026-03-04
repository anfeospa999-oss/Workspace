print("--- Diagnostico de Red ---")
hay_internet = input("¿El modem tiene luces encendidas? (si/no): ")
if hay_internet == "si":
    print("Paso 1: El equipo recibe energia.")
    luz_roja = input("¿Alguna de las luces es color ROJO? (si/no): ")
    if luz_roja =="si":
        print("fallo detectado: Problema en la fibra optica. Llame a soporte.")
    else:
        luz_amarilla = input("¿Alguna de las luces es color AMARILLO? (si/no): ")
        if luz_amarilla == "si":
            print("fallo detectado: Problema en la fibra optica. Llame a soporte.")
        else:
            print("Todo normal: Su conexion esta operando al 100%.")
else:
    print("Fallo critico: Verifique que el equipo esta conectado a la corriente.")
