from tkinter import *

ventana = Tk()
ventana.title("Grid demo")

Label(ventana, text="Nombre").grid(row=0,column=0, sticky=W, pady=10, padx=10)
Entry(ventana).grid(row=0,column=1, sticky=W, pady=10)

Label(ventana, text="Email").grid(row=1,column=0, sticky=W, pady=10, padx=10)
Entry(ventana).grid(row=1,column=1, sticky=W, pady=10)

Label(ventana, text="Edad").grid(row=2,column=0, sticky=W, pady=10, padx=10)
Entry(ventana).grid(row=2,column=1, sticky=W, pady=10)

Label(ventana, text="Password").grid(row=3,column=0, sticky=W, pady=10, padx=10)
Entry(ventana).grid(row=3,column=1, sticky=W, pady=10)

Button(ventana, text="Enviar").grid(row=4,column=0, sticky=W, pady=10, padx=10)

ventana.mainloop()
