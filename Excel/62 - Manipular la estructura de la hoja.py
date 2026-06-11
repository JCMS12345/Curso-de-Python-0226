from openpyxl import load_workbook

wb = load_workbook(filename='Productos.xlsx')
ws = wb.active

ws.insert_rows(2)
ws["A2"] = "P000"
ws["B2"] = "Producto Nuevo"
ws["C2"] = 999.99
ws["D2"] = 5

ws.delete_rows(5)

wb.save("Productos_modificados.xlsx")
print("Estructura modificada!")

