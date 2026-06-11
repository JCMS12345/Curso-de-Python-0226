import pandas as pd

datos = {
    "producto":["Laptop","Mouse","Teclado","Impresora","PC"],
    "precio":[5000,1000,2000,4000,8000],
    "stock":[10,12,15,20,3],
    "categoria":["Computadora","Accesorio","Accesorio","Accesorio","Computadora"]

}

df = pd.DataFrame(datos)

#print(df)

df.to_csv('productos.csv', index=False,encoding='utf-8')
print("Archivo CSV creado: producto.csv")

df_lectura = pd.read_csv('producto.csv')
print("\nDatos leidos del CSV")
print(df_lectura)

