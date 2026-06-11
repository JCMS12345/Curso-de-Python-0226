from tkinter import *

ventana = Tk()
ventana.title("Labels demo")
ventana.geometry("400x300")

label1 = Label(ventana, text="hola equis de")
label1.pack()

label2 = Label(ventana, text="Lol", font=("Arial", 25, "bold"), fg="red", bg="Light blue")
label2.pack()

label3 =  Label(ventana, text="Python desde 0 \nDia 14 \nTkinter", font="Courier", fg="red", bg="Light blue", justify="center")
label3.pack()

ventana.mainloop()