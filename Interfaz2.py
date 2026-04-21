#cambiar logo
from tkinter import*
ventana=Tk()
ventana.geometry('500x300')
ventana.config(bg='black')
ventana.title('Cambiar icono')
ventana.resizable(width=False,height=False)
ventana.iconbitmap('C:/Users/juanc/VSCode/Python/IMAGEN.ico')
ventana.mainloop()