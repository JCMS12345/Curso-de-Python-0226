from openpyxl import load_workbook

wb = load_workbook(filename='Productos.xlsx')
ws = wb.active

print(f"Rango de datos: {ws.dimensions}")

print(f"Ultima fila: {ws.max_row}")
print(f"Ultima columna: {ws.max_column}")

print(f"Primera fila: {ws.min_row}")
print(f"Primera columna: {ws.min_column}")

total_registros = ws.max_row -1
print(f"Total registros: {total_registros}")

