class Vehiculo:
    def __init__(self, marca: str, modelo: str, año: int):
        self.marca: str = marca
        self.modelo: str = modelo
        self.año: str = año
vehiculo_1 = Vehiculo("toyota", "corolla", 2022)
vehiculo_2 = Vehiculo("chevrolet", "camaro", 2023)
print(f"El vehiculo 1 es un {vehiculo_1.marca} {vehiculo_1.modelo} del año {vehiculo_1.año}. ")
print(f"El vehiculo 2 es un {vehiculo_2.marca} {vehiculo_2.modelo} del año {vehiculo_2.año}. ")