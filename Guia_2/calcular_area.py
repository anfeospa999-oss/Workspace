def calcular_area_rectangulo(base: float, altura: float) -> float:
    return base * altura

base = float(input("Ingrese la base del rectangulo: "))
altura = float(input("Ingrese la altura del rectangulo: "))
area = calcular_area_rectangulo(base, altura)
print("EL area del rectangulo es:", area)
