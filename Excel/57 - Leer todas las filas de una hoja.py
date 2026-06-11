from openpyxl import load_workbook

wb = load_workbook("Productos.xlsx")
ws = wb.active

print("------TODOS LOS DATOS--------")
for fila in ws.iter_rows(values_only=True):
    print(fila)

print()

print("------SOLO LOS DATOS(Sin encabezados)--------")
for fila in ws.iter_rows(min_row=2, values_only=True):
    codigo, producto, precio, stock = fila
    print(codigo, producto, precio, stock)

print()

print("--- RANGO A1:B3 ---")
for fila in ws.iter_rows(min_row=2,max_row=3, min_col=1, max_col=2 ,values_only=True):
    print(fila)

    
