ana = {
    "datos_personales":{
    "Edad": 15,
    "Grado" : "7mo",
    "Seccion" : "J"
} ,
    "notas" : {
        "Matematicas" : 95,
        "Ciencias" : 97,
        "Lenguage" : 80
    }
}

print(ana["notas"]["Matematicas"])
print(ana["datos_personales"]["Edad"])

todas_notas = list(ana["notas"].values())
promedio = sum(todas_notas)/len(todas_notas)

print(f"Promedio de {ana['datos_personales']["nombre"]} es: {promedio}")
