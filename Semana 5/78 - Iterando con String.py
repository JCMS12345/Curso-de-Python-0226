palabra = "Python"

for letra in palabra:
    print(f"letra: {letra.upper()}")


texto = "Hola Mundo"
contador_vocales = 0

for caracter in texto:
    if caracter.lower() in "aeiou":
        contador_vocales += 1
        print(f"Vocal encontrada: {caracter}")

print(f"Vocal encontrada: {contador_vocales}")

nombre = "FIBONACCI"

for i,letra in enumerate(nombre):
    print(letra*(i+1))