traducto = {
    "hola" : "hello",
    "dog" : "perro",
    "gato" : "cat",
    "casa" : "house"
}

palabra = input("Ingrese su palabra: ")
print(traducto.get(palabra, "Palabra no encontrada"))