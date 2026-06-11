print("Esto muestra del 0 al 4")
for i in range(5):
    print(i)

print("Del 1 al 5")
for i in range(1,6):
    print(i)

print("\nNumero pares del 0 al 10: ")
for i in range(0,11,2):
    print(i)

print("\nCuenta regresiva")
for i in range(10,0,-1):
    print(i)

print("Despegue! 🐱‍🏍")

numero = 7
print(f"\nTabla del numero")
for i in range(1,11):
    resultado = numero * i
    print(f"{numero} por {i} = {resultado}")