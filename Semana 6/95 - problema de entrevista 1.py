def devolver_distintos(a,b,c):

    suma = a + b + c
    numeros = [a,b,c]
    numeros.sort()

    if suma > 15:
        return numeros[2]
    elif suma < 10:
        return numeros[0]
    else:
        return numeros[1]

print(devolver_distintos(5,6,7))
print(devolver_distintos(1,2,3))
print(devolver_distintos(3,4,5))
