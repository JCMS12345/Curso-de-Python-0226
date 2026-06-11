from openpyxl import Workbook

wb = Workbook()
ws = wb.active
ws.title = "Ventas"

ws.append(["Productos", "cantidad","Precio Unit.","Subtotal","IVA","Total"])

productos = [
    ["Laptop",2,8500],
    ["Mouse",3,50],
    ["Teclado",1,100],
    ["Monitor",3,2500],
]

for i,(producto,cantidad, precio) in enumerate(productos, start=2):
    ws[f"A{i}"] = producto
    ws[f"B{i}"] = cantidad
    ws[f"C{i}"] = precio

    ws[f"D{i}"] = f"=B{i}*C{i}"
    ws[f"E{i}"] = f"=D{i}*0.12"
    ws[f"F{i}"] = f"=D{i}+E{i}"

fila_total = len(productos) + 2
ws[f"A{fila_total}"] = "TOTALES"
ws[f"D{fila_total}"] = f"=SUM(D2:D{fila_total - 1})"
ws[f"E{fila_total}"] = f"=SUM(E2:E{fila_total - 1})"
ws[f"C{fila_total}"] = f"=SUM(F2:F{fila_total - 1})"

ws["H1"] = "ESTADISTICAS"
ws["H2"] = "Promedio"
ws["I2"] = "=AVERAGE(C2:C5)"

ws["H3"] = "Maximo"
ws["I3"] = "=MAX(F2:F5)"

ws["H4"] = "Minimo"
ws["I4"] = "=MIN(F2:F5)"

ws["H5"] = "Contar"
ws["I5"] = "=COUNT(B2:B5)"

wb.save("ventas_con_formulas.xlsx")
print("Archivo con formulas creado!")

