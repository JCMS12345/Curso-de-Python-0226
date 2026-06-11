persona = {
    "nombre": "Carlos",
    "edad": 14,
}

animal = dict(especie =  "Perro", nombre = "Max", edad = 4)

print(animal)
print(persona)

print(animal["nombre"])

vacio = {}
vacio2 = dict()

print(type(vacio2))

pares = [("a",1), ("b",2), ("c",3), ("d",4)]
letras = dict(pares)
print(letras)

materias = ["matematicas", "Ciencias", "Lenguaje"]
notas = [90,85,95]
calificaciones = dict(zip(materias, notas))
print(calificaciones)