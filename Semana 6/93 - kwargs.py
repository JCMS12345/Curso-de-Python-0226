def mostrar_info(**datos):
    print("Informacion recibida")
    for clave,valor in datos.items():
        print(f"{clave}: {valor}")


mostrar_info(nombre="Ana", apellido="Pedro", ciudad="Guatemala", edad=25)
print()
mostrar_info(nombre="Juan", apellido="Fernet", edad=25, ciudad="Antigua Guamtela", sexo="Masculino")
print()
mostrar_info(producto="Laptop", stock=10, marca="HP")
