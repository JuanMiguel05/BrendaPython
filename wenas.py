import tkinter as tk

ventana = tk.Tk()
ventana.title("Mi primera GUI")
ventana.geometry("30000x200")

etiqueta = tk.Label(ventana, text="Hola mundo")
etiqueta.pack()

boton = tk.Button(ventana, text="Click aquí")
boton.pack()

ventana.mainloop()
