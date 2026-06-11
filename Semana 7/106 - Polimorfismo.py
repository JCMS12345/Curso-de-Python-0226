import math


class Forma:

    def __init__(self,nombre):
        self.nombre = nombre

    def calcular_area(self):
        pass

    def describir(self):

        area = self.calcular_area()
        print(f"{self.nombre}: Area =  {area}")

class Rectangulo(Forma):
    def __init__(self,ancho, alto):
        super().__init__("Rectangulo")
        self.alto = alto
        self.ancho = ancho

    def calcular_area(self):

        return (self.ancho * self.alto)

class Circulo(Forma):

    def __init__(self,radio):
        super().__init__("Circulo")
        self.radio = radio

    def calcular_area(self):

        return math.pi * self.radio

class Triangulo(Forma):

    def __init__(self,base,altura):
        super().__init__("Triangulo")
        self.base = base
        self.altura = altura

    def calcular_area(self):
        return self.base * self.altura / 2

formas = [
    Rectangulo(10,20),
    Circulo(7),
    Triangulo(3,4)
]

for forma in formas:
    print(f"{forma.nombre} tiene un area {forma.calcular_area()} cm2")
