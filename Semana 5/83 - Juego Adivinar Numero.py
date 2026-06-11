import random

print("="*50)
print("🕹 Adivina el numero".center(50))
print("="*50)
print("Adivina el numero entre 1 y 100".center(50))
print("❤ Tienes 7 vidas")
print("="*50)

numero_secreto = random.randint(1, 100)
print("Estoy pensando un numero...")
print()

vidas = 7
gano = False

while vidas > 0:

    corazones = "❤"*vidas
    print(f"\nVidas: {corazones}")
    print(f"Intento {8- vidas} de 7")

    try:
        adivinanza = int(input("Ingresa el numero: "))

    except:
        print("❌ Error: Ingrese un numero valido")
        continue

    if adivinanza == numero_secreto:
        print("\n"+"*50")
        print("Felicidades".center(50))
        print("="*50)
        print(f"Adivinaste el numero secreto: {numero_secreto}")
        print(f"Lo lograste con {vidas} vidas restantes")
        gano = True
        break
    else:
        vidas -= 1
        if adivinanza < numero_secreto:
        print(f"Muy bajo! El numero es mayor que {adivinanza}")
        else:
        print(f"Muy alto! El numero es menor que {adivinanza}")

        if vidas > 0:
        print(f"💔 Perdiste una vida1 Te quedan {vidas} vidas")

if not gano:
    print("\n" + "*50")
    print("Game Over".center(50))
    print("=" * 50)
    print(f"Se acabaron las vidas")
    print(f"El numero secreto era: {numero_secreto}")

print("\n Gracias por jugar!")
