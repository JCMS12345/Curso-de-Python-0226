class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

persona1 = Persona("Ana", 18)
persona2 = Persona("Juana", 18)

print(f"{persona1.nombre} tiene, {persona1.edad} años")
print(f"{persona2.nombre} tiene, {persona2.edad} años")

persona1.edad = 26

print(f"{persona1.nombre} tiene, {persona1.edad} años")
