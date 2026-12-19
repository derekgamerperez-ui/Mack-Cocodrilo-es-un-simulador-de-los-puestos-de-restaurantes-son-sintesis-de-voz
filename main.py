
import tkinter as tk
from tkinter import messagebox
import pyttsx3


# FUNCION DE VOZ
def hablar(texto):
    voz = pyttsx3.init('sapi5')
    voz.setProperty('rate', 160)
    voz.setProperty('volume', 1.0)
    voz.say(texto)
    voz.runAndWait()
    voz.stop()


# CONFIGURACION
ventana = tk.Tk()
ventana.title("DK Fast Food")
ventana.geometry("700x600")
ventana.configure(bg="#f5f5f5")
ventana.resizable(False, False)

pedido = tk.StringVar(value="Ningún producto seleccionado")
precio = 0


# TITULO
titulo = tk.Label(
    ventana,
    text="🍔 MackCocodrilo Fast Food 🍟",
    font=("Arial", 25, "bold"),
    bg="#f5f5f5",
    fg="#e67e22"
)
titulo.pack(pady=20)

subtitulo = tk.Label(
    ventana,
    text="¡Bienvenido! Selecciona tu comida favorita",
    font=("Arial", 12),
    bg="#f5f5f5"
)
subtitulo.pack()


# FUNCION PARA SELECCIONAR
def seleccionar(nombre, costo):
    global precio

    precio = costo
    pedido.set(nombre)

    resultado.config(
        text=f"Producto: {nombre}\nPrecio: RD${costo}"
    )

    hablar(f"Has seleccionado {nombre}. Cuesta {costo} pesos.")


# MENU
menu = tk.Frame(ventana, bg="#f5f5f5")
menu.pack(pady=30)

productos = [
    ("🍔 Hamburguesa", 550),
    ("🍕 Pizza", 450),
    ("🍟 Papas fritas", 120),
    ("🥤 Refresco", 80)
]

for i, (nombre, costo) in enumerate(productos):
    boton = tk.Button(
        menu,
        text=f"{nombre}\nRD${costo}",
        font=("Arial", 14, "bold"),
        width=20,
        height=3,
        bg="#f39c12",
        fg="white",
        command=lambda n=nombre, c=costo: seleccionar(n, c)
    )

    boton.grid(row=i // 2, column=i % 2, padx=10, pady=10)


# RESULTADO
resultado = tk.Label(
    ventana,
    text="Selecciona un producto",
    font=("Arial", 13),
    bg="#f5f5f5"
)
resultado.pack(pady=10)


# CONFIRMAR PEDIDO
def confirmar():
    if precio == 0:
        messagebox.showwarning(
            "Atención",
            "Primero selecciona un producto."
        )
        return

    hablar("¿Deseas confirmar tu pedido?")
    respuesta = messagebox.askyesno(
        "Confirmar pedido",
        f"¿Deseas pedir {pedido.get()}?"
    )

    if respuesta:
        hablar("¡Tu pedido ha sido confirmado! Gracias por visitarnos.")
        messagebox.showinfo(
            "Pedido confirmado",
            "¡Gracias por comprar en Mackcocodrilo Fast Food!"
        )
    else:
        hablar("Pedido cancelado.")


boton_confirmar = tk.Button(
    ventana,
    text="CONFIRMAR PEDIDO",
    font=("Arial", 14, "bold"),
    bg="#27ae60",
    fg="white",
    width=25,
    height=2,
    command=confirmar
)
boton_confirmar.pack(pady=15)


# BIENVENIDA
ventana.after(500, lambda: hablar("Bienvenido a MackCocodrilo Fast Food. Selecciona tu comida favorita."))

ventana.mainloop()
