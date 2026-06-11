class animal:
    def __init__(self,nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def hacer_sonido(self):
        print(f"{self.nombre} hace un sonido")

    def mostra_info(self):
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad}")

class Perro(animal):

   

    def hacer_sonido(self):
        print(f"{self.nombre} Guau guau")

    def traer_pelota(self):
        print(f"{self.nombre} traer Pelota")

class Gato(animal):



    def hacer_sonido(self):
        print(f"{self.nombre} Miau mia")

    def ronronear(self):
        print(f"{self.nombre} Ronronear")

perro = Perro("Max",2)
gato = Gato("Luna",3)

perro.hacer_sonido()
perro.traer_pelota()
perro.mostra_info()

print()

gato.hacer_sonido()
gato.mostra_info()


