producto = {
    "nombre": "laptop",
    "precio": 100,
    "stock" : 2
}

print(producto["nombre"])
print(producto["precio"])
#print(producto["color"])

print(producto.get("stock"))
print(producto.get("nombre"))
print(producto.get("color"))

print("stock" in producto)
print("descuento" in producto)