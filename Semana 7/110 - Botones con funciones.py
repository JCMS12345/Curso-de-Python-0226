from tkinter import *

ventana = Tk()
ventana.geometry("400x300")
ventana.title("Botones Demo")

contador = 0

def incrementar():
    global contador
    contador += 1
    etiqueta.config(text=f"Contador {contador}")

def resetear():
    global contador
    contador = 0
    etiqueta.config(text=f"Contador {contador}")

def cerrar():
    ventana.destroy()

etiqueta = Label(ventana, text=f"contador {contador}", font=("Arial", 20),)

etiqueta.pack(pady=20)

btn_incrementar = Button(ventana, text="Incrementar", command=incrementar, font=("Arial", 12),bg="Light blue",fg="white")
btn_incrementar.pack(pady=20)

btn_resetear = Button(ventana, text="Resetear",command=resetear, font=("Arial", 12),bg="Light blue",fg="white")
btn_resetear.pack(pady=20)

btn_cerrar = Button(ventana, text="Cerrar", command=cerrar, font=("Arial", 12),bg="Light blue",fg="white")
btn_cerrar.pack(pady=20)

ventana.mainloop()
