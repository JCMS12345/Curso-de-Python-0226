def mostrar_argumentos(*args):

    print(f"Recibiste {len(args)} argumentos")
    for i,arg in enumerate(args):
        print(f"Argumento {i}: {arg}")

mostrar_argumentos("Hola",42,True,[1,2,3])