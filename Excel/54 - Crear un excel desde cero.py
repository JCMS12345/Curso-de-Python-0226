from openpyxl import load_workbook, Workbook

wb = Workbook()
ws = wb.active

ws.title = "Datos"

ws["A1"] = "Nombre"
ws["B1"] = "Edad"
ws["C1"] = "Ciudad"

ws["A2"] = "Carlos"
ws["B2"] = 27
ws["C2"] = "Guatemala"

ws["A3"] = "Lila"
ws["B3"] = 28
ws["C3"] = "Antigua"

ws.cell(row=4, column=1, value="Juan")
ws.cell(row=4, column=2, value="18")
ws.cell(row=4, column=3, value="Xela")

wb.save("mi_primer_excel.xlsx")

print("✅Archivo creado: mi_primer_excel.xlsx")



