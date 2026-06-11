import pandas as pd


datos = {
    "nombre":["Ana","Carlos","Maria","Juan","Sofia"],
    "edad":[25,30,32,35,28],
    "ciudad":["GT","Antigua","Xela","Coban","Peten"],
    "salario":[5000,2000,3000,4000,1000]

}

df = pd.DataFrame(datos)

print("Primeras 3  filas: \n")
print(df.head(3))

print("\nInformacion General: \n")
print(df.info())

print("\nEstadisticas: \n")
print(df.describe())

print("\nColumnas: ", df.columns.tolist())

print("\Forma: ", df.shape)
