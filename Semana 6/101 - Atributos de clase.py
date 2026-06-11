class Estudiante:
    escuela = "Folia"
    total_estudiantes = 0

    def __init__(self, nombre, carrera):
        self.nombre = nombre
        self.carrera = carrera

        Estudiante.total_estudiantes += 1

est1 = Estudiante("Ana", carrera="Ingenieria")
est2 = Estudiante("Carlos", carrera="Medicina")
est3 = Estudiante("Juan", carrera="Derecho")

print(f"{est1.nombre} estudia en  {est1.escuela}")
print(f"{est2.nombre} estudia en  {est2.escuela}")
print(f"{est3.nombre} estudia en  {est3.escuela}")

print()

print(f"Total de estudiantes: {Estudiante.total_estudiantes}")

Estudiante.escuela = "Escuela central"

print()
print(f"{est1.nombre} estudia en  {est1.escuela}")
print(f"{est2.nombre} estudia en  {est2.escuela}")
print(f"{est3.nombre} estudia en  {est3.escuela}")