from tkinter import *

ventana = Tk()
ventana.title("Entry demo")
ventana.geometry("400x300")

def mostrar_texto():
    texto = entrada.get()
    etiqueta_resultado.config(text=f"Escribiste: {texto}")

etiqueta_resultado = (Label(ventana, text="Escribe algo: ", font=("Arial", 12)))
etiqueta_resultado.pack(pady=10)

entrada = (Entry(ventana, text="Escribe algo", font=("Arial", 12)))

entrada.pack(pady=10)

Button(ventana, text="Mostrar", command=mostrar_texto, bg="blue", fg="white").pack(pady=10)

ventana.mainloop()

