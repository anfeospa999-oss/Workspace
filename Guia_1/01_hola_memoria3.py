#A veces necesitamos saber exactamente QUE tipo de dato tiene una caja
#Usamos la funcion type() para que python nos revele el secreto
dato_desconocido = "100" # ¡Atencion! Es un numero, pero esta entre comillas. es un string
print(f"El dato es: {dato_desconocido} y es de tipo: {type(dato_desconocido)}")
#conversion (Casting): Transformando la caja de Texto a numero (Integer)
dato_convertido = int(dato_desconocido)
#Ahora si podemos hacer matematicas
print(f"suma matematica real: {dato_convertido + 50}")