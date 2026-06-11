"""
Problema: En una pais existen las siguientes reglas
1. Los mayores de edad pueden entrar en discotes
2. Los mayores de edad puede beber
3. Los mayores de 30 no pueden ingresar a discotecas
4. Las personas con 20 o 25 años tienen entrada gratis"""


respuestas = {
    True : "Si",
    False : "No"
}

edad = int(input("Ingrese su edad: "))
print(f"✔Puede entrar: {respuestas[edad>=18 and edad<30]}")
print(f"👨🏻‍💼Puede beber: {respuestas[edad>=18]}")
print(f"Tiene entrada gratis?: {respuestas[edad==20 or edad==25]}")

