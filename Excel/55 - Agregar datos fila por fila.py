from openpyxl import Workbook

wb = Workbook()
ws = wb.active
ws.title = "Productos"

encabezados = ["Codigo", "Productos", "Precio", "Stock"]
ws.append(encabezados)

productos = [
    ["P001","Laptop",6500,10],
    ["P002","Mouse",100,5],
    ["P003","Teclado",200,4],
    ["P004","Monitor",1500,2],
    ["P005","Webcam",125,2],
]

for producto in productos:
    ws.append(producto)

wb.save("Productos.xlsx")

print("✅Archivo Productos.xlsx creado con exito")