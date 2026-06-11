contador = 1

while contador <= 5:
    print(f"Vuelta numero {contador}")
    contador += 1

suma = 0
numero = 1
while numero <= 10:
    suma += numero
    print(f"numero: {numero} - suma: {suma}")
    numero +=1
print(f"Suma total del 1 al 10: {suma}")

password = ''
while password != 'Zanahoria12':
    password = input("Ingres su password: ")
    if password != 'Zanahoria12':
        print("Contraseña incorrecta. Intente de nuevo")

print("Password Correcto")