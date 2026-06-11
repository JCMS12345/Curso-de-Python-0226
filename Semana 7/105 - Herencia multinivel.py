class SerVivo:
    def __init__(self,nombre):
        self.nombre = nombre
        self.vivo = True

    def respira(self):

        if self.vivo:
            print(f"{self.nombre} esta respirando")

class Anima(SerVivo):
    def __init__(self,nombre,tipo):
        super().__init__(nombre)
        self.tipo = tipo

    def moverse(self):
            print(f"{self.nombre} se esta moviendo")

class Mamifero(Anima):

        def __init__(self,nombre,tipo):
            super().__init__(nombre,tipo)
            self.temperatura = "sangre caliente"

        def amamantar(self):
            print(f"{self.nombre} amamanta a sus crias")

perro = Mamifero("Max","Husky")

print()
perro.respira()
perro.moverse()
perro.amamantar()