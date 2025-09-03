import tkinter as tk

# Lista de algunas sugerencias principales
sugerencias = [
    "google maps", "pan de queso", "gmail", "youtube", "musica para estudiar", "amaneceres", "estudiar en cartagena", "balones", "vacas",
    "spotify", "python", "pandas", "numeros pares", "chatgpt", "Videos Graciosos", "Duendes reales captados en camara", "juegos",
    "Movimientos teluricos", "Empleo cartagena", "Minecraft", "sirenas reales","campo de girasoles","limon", "antilope", "acido"
]

def actualizar(event):
    entrada = caja.get().lower()
    lista.delete(0, tk.END)
    for s in sugerencias:
        if entrada in s.lower():
            lista.insert(tk.END, s)

def elegir(event):
    seleccion = lista.get(tk.ACTIVE)
    caja.delete(0, tk.END)
    caja.insert(0, seleccion)

ventana = tk.Tk()
ventana.title("Buscador con sugerencias")

caja = tk.Entry(ventana, width=55)
caja.pack()
caja.bind("<KeyRelease>", actualizar)

lista = tk.Listbox(ventana, width=55)
lista.pack()
lista.bind("<Double-Button-1>", elegir)

ventana.mainloop()