from openpyxl import load_workbook, Workbook

wb = Workbook()

ws1 = wb.active
ws1.title = "Ventas"

ws2 = wb.create_sheet("Gastos")
ws4 = wb.create_sheet("Resumen")
ws3 = wb.create_sheet(title="Datos", index=0)

print(wb.sheetnames)

ws1.append(["Mes", "Ventas"])
ws1.append(["Enero", 15000])
ws1.append(["Febrero", 18000])

ws1.append(["Mes", "Gastos"])
ws1.append(["Enero", 7000])
ws1.append(["Febrero", 8000])

ws_copia = wb.copy_worksheet(ws1)
ws_copia.title = "Ventas_Backup"

del wb["Datos"]

wb.save('Libro_multiple_hojas.xlsx')