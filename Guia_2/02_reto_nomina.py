def calcular_salario_neto(salario_base: float, bonificacion: float = 0.0) -> float:
    descuento = salario_base * 0.08
    salario_final = salario_base - descuento + bonificacion
    
    return salario_final

salario = float(input("Ingrese el salario base: "))
bono = float(input("Ingrese la bonificación (si no hay, escriba 0): "))

resultado = calcular_salario_neto(salario, bono)

print("El salario neto es:", resultado)