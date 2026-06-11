from openpyxl import load_workbook

wb = load_workbook(filename='Productos.xlsx')
ws = wb.active

ws["C2"] = 899.00

ws.cell(row=3, column=4, value=60)

aumentos = {
    "C3": 175,
    "C4": 500,
    "C5": 2500,
}

for celda, nuevo_valor in aumentos.items():
    ws[celda].value = nuevo_valor

wb.save('productos_actualizado.xlsx')
print("❗Precio actualizados")

