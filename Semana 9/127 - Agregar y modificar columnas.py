import pandas as pd

datos = {
    "producto":["Laptop","Mouse","Teclado"],
    "precio":[5000,100,500],
    "cantidad":[2,10,5],
}

df = pd.DataFrame(datos)
print("Original")
print(df)

df["Total"]=df["precio"]*df["cantidad"]
print("\nCon columna total: ")
print(df)

df["descuento"] = df["Total"] * 0.10
df["Total final"] = df["Total"] - df["descuento"]
print("\nCon descuento: ")
print(df)

df["precio"] = df["precio"] * 1.05
print("\nPrecio aumentado 5%")
print(df)

