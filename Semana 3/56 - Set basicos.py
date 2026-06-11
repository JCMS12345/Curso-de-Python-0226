letras = {"a", "b", "c", "a", "c", "b"}
print(letras)

frutas = {"manzana", "banana", "naranja"}

frutas.add("uva")
frutas.remove("naranja")
frutas.discard("kiwi")
print(frutas)

print(len(frutas))
print("uva" in frutas)