class MascotaVirtual:
    def __init__(self, nombre: str):
        self.nombre: str = nombre
        self.energia: int = 10
    def jugar(self) -> None:
        self.energia -= 3
        print(f"{self.nombre} jugo y ahora tiene {self.energia}. ")
    def dormir(self) -> None:
        self.energia += 5
        print(f"{self.nombre} durmio y ahora tiene {self.energia} ")
mascota = MascotaVirtual("Zeus")
mascota.jugar()
mascota.dormir()



        
