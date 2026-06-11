notas = {
    "matematica" : 90,
    "ciencias" : 80,
    "lenguaje" : 70,
}

print(notas.keys())
print(notas.values())
print(notas.items())

lista_materias = list(notas.keys())
print(lista_materias)

lista_notas = list(notas.values())
print(lista_notas)

lista_pares = list(notas.items())
print(lista_pares)
