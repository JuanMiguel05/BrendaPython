#Creacion de ventana
from tkinter import*
ventana=Tk()
ventana.geometry('500x300')
ventana.config(bg='blue')
ventana.title('VENTANA PRINCIPAL')
ventana.resizable(width=False,height=False)
ventana.mainloop()