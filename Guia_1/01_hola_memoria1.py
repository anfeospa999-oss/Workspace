#1. Salida estatica: El programa "habla" mostrando un texto en pantalla print
print("iniciando el sistema de diagnostico...")
#2. Asignacion de estado: Gaurdando valores en la memoria (creando "cajas")
temperatura_cpu = 45
voltaje = 1.2
estado_sistema = "Estable"
#3. REcuperacion e interpolacion (La letra 'f' antes de las comillas permite mostrar valores de variables)
print(f"Estado_actual: {estado_sistema}")
print(f"Lecturas: {temperatura_cpu}°C, {voltaje}V")
#4.El flujo termina cuando no hay mas lineas de codigo
print("diagnostico finalizado.")
