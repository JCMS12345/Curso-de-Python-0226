import pandas as pd

datos = {
    "producto":["Laptop","Mouse","Teclado","Impresora","PC"],
    "precio":[5000,1000,2000,4000,8000],
    "stock":[10,12,15,20,3],
    "categoria":["Computadora","Accesorio","Accesorio","Accesorio","Computadora"]

}

df = pd.DataFrame(datos)

caros = df[df["producto"] > 10]
print("Productos caros (>1000)")
print(caros)

computadoras = df[df["categoria"] == "Computadora"]
print("computadoras")
print(computadoras)

stock_bajos = df[df["stock"] <20 & df["precio"] >10]
print("stock_bajo y precio > 10")
print(stock_bajos)

destacados = df[df["Precio"] > 20 | df["Stock"] > 10]
print("destacados")
print(destacados)

