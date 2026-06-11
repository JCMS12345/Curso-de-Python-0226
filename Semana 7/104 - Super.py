class Vehiculo:

    def __init__(self, marca, modelo, anio):
        self.marca = marca
        self.modelo = modelo
        self.anio = anio

    def mostrar_info(self):
        print(f"{self.marca} {self.modelo} {self.anio}")

class Auto(Vehiculo):
    def __init__(self,marca,modelo,anio,num_puertas):
        super().__init__(marca,modelo,anio)
        self.num_puertas = num_puertas

    def mostrar_info(self):
        super().mostrar_info()
        print(f"Puertas: {self.num_puertas}")

class Moto(Vehiculo):
    def __init__(self,marca,modelo,anio,cilindrada):
        super().__init__(marca,modelo,anio)
        self.cilindrada = cilindrada

    def mostrar_info(self):
        super().mostrar_info()
        print(f"Cilindrada: {self.cilindrada}")

auto = Auto("Toyota","Corolla",2025,4)
moto = Moto("CF","450MT",2026,450)

print()
auto.mostrar_info()
print()
moto.mostrar_info()

