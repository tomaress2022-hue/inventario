
from database.database import Database

class ProductoModel:
    def __init__(self):
        self.db = Database()

    def agregar_producto(self, nombre, precio, stock):
        query = "INSERT INTO productos(nombre, precio, stock) VALUES (?, ?, ?)"
        self.db.execute(query, (nombre, precio, stock))

    def obtener_productos(self):
        query = "SELECT * FROM productos"
        return self.db.execute(query).fetchall()

    def eliminar_producto(self, producto_id):
        query = "DELETE FROM productos WHERE id=?"
        self.db.execute(query, (producto_id,))
