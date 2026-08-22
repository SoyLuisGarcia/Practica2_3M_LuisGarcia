import tkinter as tk
import estilos


def crear_tarjeta(ventana):
    tarjeta = tk.Frame(ventana, bg=estilos.COLOR_TARJETA, bd=0)
    tarjeta.place(
        x=30,
        y=30,
        width=estilos.ANCHO_TARJETA,
        height=estilos.ALTO_TARJETA,
    )
    return tarjeta


def crear_titulo(tarjeta):
    lblTitulo = tk.Label(
        tarjeta,
        text="Bienvenido",
        font=estilos.FUENTE_TITULO,
        bg=estilos.COLOR_TARJETA,
        fg=estilos.COLOR_ACENTO,
    )
    lblTitulo.place(x=20, y=20)
    return lblTitulo


def crear_subtitulo(tarjeta):
    lblSubtitulo = tk.Label(
        tarjeta,
        text="Ingresa tu nombre para continuar",
        font=estilos.FUENTE_SUBTITULO,
        bg=estilos.COLOR_TARJETA,
        fg=estilos.COLOR_TEXTO,
    )
    lblSubtitulo.place(x=20, y=60)
    return lblSubtitulo


def crear_etiqueta_nombre(tarjeta):
    lbNombre = tk.Label(
        tarjeta,
        text="Nombre:",
        font=estilos.FUENTE_ETIQUETA,
        bg=estilos.COLOR_TARJETA,
        fg=estilos.COLOR_TEXTO,
    )
    lbNombre.place(x=20, y=100)
    return lbNombre


def crear_campo_nombre(tarjeta):
    tbNombre = tk.Entry(
        tarjeta,
        font=estilos.FUENTE_CAMPO,
        bg=estilos.COLOR_ENTRY_FONDO,
        fg=estilos.COLOR_ENTRY_TEXTO,
        relief="flat",
        highlightthickness=2,
        highlightbackground=estilos.COLOR_ACENTO,
        highlightcolor=estilos.COLOR_ACENTO,
    )
    tbNombre.place(x=20, y=130, width=320, height=32)
    return tbNombre


def crear_boton_aceptar(tarjeta, comando):
    btnAceptar = tk.Button(
        tarjeta,
        text="Aceptar",
        command=comando,
        font=estilos.FUENTE_BOTON,
        bg=estilos.COLOR_BOTON_ACEPTAR,
        fg=estilos.COLOR_BOTON_ACEPTAR_TEXTO,
        relief="flat",
        activebackground=estilos.COLOR_BOTON_ACEPTAR_HOVER,
        cursor="hand2",
    )
    btnAceptar.place(x=20, y=190, width=150, height=38)
    btnAceptar.bind("<Enter>", lambda e: btnAceptar.config(bg=estilos.COLOR_BOTON_ACEPTAR_HOVER))
    btnAceptar.bind("<Leave>", lambda e: btnAceptar.config(bg=estilos.COLOR_BOTON_ACEPTAR))
    return btnAceptar


def crear_boton_cancelar(tarjeta, comando):
    btnCancelar = tk.Button(
        tarjeta,
        text="Cancelar",
        command=comando,
        font=estilos.FUENTE_BOTON,
        bg=estilos.COLOR_BOTON_CANCELAR,
        fg=estilos.COLOR_BOTON_CANCELAR_TEXTO,
        relief="flat",
        activebackground=estilos.COLOR_BOTON_CANCELAR_HOVER,
        cursor="hand2",
    )
    btnCancelar.place(x=190, y=190, width=150, height=38)
    btnCancelar.bind("<Enter>", lambda e: btnCancelar.config(bg=estilos.COLOR_BOTON_CANCELAR_HOVER))
    btnCancelar.bind("<Leave>", lambda e: btnCancelar.config(bg=estilos.COLOR_BOTON_CANCELAR))
    return btnCancelar