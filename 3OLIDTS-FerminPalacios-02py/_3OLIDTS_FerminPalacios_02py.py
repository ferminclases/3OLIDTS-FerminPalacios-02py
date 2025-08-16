import tkinter as ttk

ventana = ttk.Tk()
ventana.title("practica 02 Python")
ventana.geometry("520x480")
etiqueta1 = ttk.Label(ventana, text="ingrese su nombre: ")
etiqueta1.place(x=120, y=100)
entrada= ttk.Entry()
entrada.place(x=120,y=160, width=200)
btnAceptar = ttk.Button(text="aceptar")
btnAceptar.place(x=120, y=200, width=100)
btnCancelar = ttk.Button(text="Cancelar")
btnCancelar.place(x=300, y=200, width=100)
ventana.mainloop()

