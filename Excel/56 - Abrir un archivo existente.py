from openpyxl import load_workbook

wb = load_workbook(filename="Productos.xlsx")

ws = wb.active

print(f"Celda A1: {ws['A1'].value}")
print(f"Celda B21: {ws['B2'].value}")

celda = ws.cell(row=2, column=3)

print(celda.value)
