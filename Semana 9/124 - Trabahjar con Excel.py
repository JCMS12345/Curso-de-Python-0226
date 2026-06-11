import pandas as pd

ventas = {
    "fecha":["2026-05-10","2025-10-25","2026-1-1","2026-01-04"],
    "Vendedor":["Jose","Ana","Carlos","Juan"],
    "producto":["Laptop","Mouse","Teclado","Monitor"],
    "Cantidad":[1,2,3,4],
    "Total":[1000,2000,3440,5200]
    }

df = pd.DataFrame(ventas)

#print(df)

df.to_excel("ventas.xlsx", index=False,sheet_name="Enero")
print("Archivo Excel Creado: ventas.xlsx")

df_excel = pd.read_excel("ventas.xlsx", sheet_name="Enero")
print("\nDatos leidos de Excel")
print(df_excel)


