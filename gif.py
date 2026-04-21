#agregar un gif en python
from tkinter import*
ventana=Tk()
ventana.geometry('700x800')
ventana.config(bg='blue')
ventana.title('EJEMPLO DE IMAGEN')
#Crear la imagen
imagenL=PhotoImage(file="C:/Users/juanc/VSCode/Python/Bob.gif")
lblImagen=Label(ventana,image=imagenL).place (x=100,y=100)
ventana.mainloop()