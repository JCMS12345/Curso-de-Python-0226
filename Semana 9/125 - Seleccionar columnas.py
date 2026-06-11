import pandas as pd


datos = {
    "nombre":["Ana","Carlos","Maria","Juan","Sofia"],
    "edad":[25,30,32,35,28],
    "ciudad":["GT","Antigua","Xela","Coban","Peten"],
    "salario":[5000,2000,3000,4000,1000]

}

df = pd.DataFrame(datos)

nombres=df["nombre"]
print("Solo nombres")
print(nombres)

info_basicos=df[["nombre","edad"]]
print("\nNombre y edad")
print(info_basicos)

mayores_25 = df[df["edad"]>25]
print("Persona mayores de 25")
print(mayores_25)

