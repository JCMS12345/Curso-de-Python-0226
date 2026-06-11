from openpyxl import Workbook
from openpyxl.styles import fonts, Font

wb = Workbook()
ws = wb.active

ws["A1"] = "Texto Normal"



ws["A2"] = "Texto en Negrita"
ws["A2"].font = Font(bold=True)

ws["A3"] = "Texto Grande e italica"
ws["A3"].font = Font(size=16, italic=True)

ws["A2"] = "Texto Azul"
ws["A2"].font = Font(color="0066cc")

ws["A5"] = "TITULO PRINCIPAL"
ws["A5"].font = Font(
    name="Arial",
    size=20,
    bold=True,
    italic=True,
    color="990000"
)

wb.save("ejemplo_fuentes.xlsx")
print("Libro creado")
