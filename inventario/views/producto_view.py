
import tkinter as tk
from tkinter import ttk, messagebox
from controllers.producto_controller import ProductoController

class ProductoView:
    def __init__(self, root):
        self.controller = ProductoController()

        self.root = root
        self.root.title("Sistema Inventario")
        self.root.geometry("700x500")

        tk.Label(root, text="Nombre").pack()
        self.nombre = tk.Entry(root)
        self.nombre.pack()

        tk.Label(root, text="Precio").pack()
        self.precio = tk.Entry(root)
        self.precio.pack()

        tk.Label(root, text="Stock").pack()
        self.stock = tk.Entry(root)
        self.stock.pack()

        tk.Button(root, text="Agregar", command=self.agregar_producto).pack(pady=10)

        self.tabla = ttk.Treeview(root, columns=("ID", "Nombre", "Precio", "Stock"), show="headings")
        self.tabla.heading("ID", text="ID")
        self.tabla.heading("Nombre", text="Nombre")
        self.tabla.heading("Precio", text="Precio")
        self.tabla.heading("Stock", text="Stock")
        self.tabla.pack(fill="both", expand=True)

        tk.Button(root, text="Eliminar", command=self.eliminar_producto).pack(pady=10)

        self.cargar_datos()

    def agregar_producto(self):
        nombre = self.nombre.get()
        precio = self.precio.get()
        stock = self.stock.get()

        if not precio.isdigit() or not stock.isdigit():
            messagebox.showerror("Error", "Precio y stock deben ser numéricos")
            return

        self.controller.agregar(nombre, float(precio), int(stock))
        self.cargar_datos()

    def cargar_datos(self):
        for item in self.tabla.get_children():
            self.tabla.delete(item)

        for row in self.controller.listar():
            self.tabla.insert("", tk.END, values=row)

    def eliminar_producto(self):
        item = self.tabla.selection()

        if not item:
            return

        producto_id = self.tabla.item(item)["values"][0]

        confirmar = messagebox.askyesno("Confirmar", "¿Eliminar producto?")

        if confirmar:
            self.controller.eliminar(producto_id)
            self.cargar_datos()
