import tkinter as tk
from tkinter import messagebox

import estilos
import componentes


def mensaje():
    nombre = tbNombre.get()
    if nombre.strip() == "":
        messagebox.showwarning("Falta información", "Por favor escribe tu nombre antes de continuar")
        return
    messagebox.showinfo("Nombre de Usuario", "Bienvenido : " + nombre)


ventana = tk.Tk()
ventana.title("Actividad 02 - Pantalla Personalizada")
ventana.geometry(f"{estilos.ANCHO_VENTANA}x{estilos.ALTO_VENTANA}")
ventana.configure(bg=estilos.COLOR_FONDO)
ventana.resizable(False, False)

tarjeta = componentes.crear_tarjeta(ventana)
componentes.crear_titulo(tarjeta)
componentes.crear_subtitulo(tarjeta)
componentes.crear_etiqueta_nombre(tarjeta)
tbNombre = componentes.crear_campo_nombre(tarjeta)
componentes.crear_boton_aceptar(tarjeta, mensaje)
componentes.crear_boton_cancelar(tarjeta, ventana.quit)

ventana.mainloop()