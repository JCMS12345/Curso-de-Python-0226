def calcular_promedio(nombre, *notas ):

    if( len(notas ) == 0 ):
        return f"{nombre} no promedio"

    promedio = sum(notas)/len(notas)
    return f"{nombre} promedio es: {promedio:.2f}"

print(calcular_promedio("Ana",95,60,95))
print()
print(calcular_promedio("Fer",60,60,65))