punto = (10,20)
#punto[0] = 15

#unpacking

x, y = punto
print(f"x={x} y={y}")

#unpacking con asterisco

numeros = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10)

primero, segundo, *resto =  numeros
print(primero)
print(segundo)
print(resto)

t = (1,2,3)
lista = list(t)
lista.append(4)
nueva = tuple(lista)
print(nueva)