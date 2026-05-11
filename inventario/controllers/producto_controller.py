
from models.producto_model import ProductoModel

class ProductoController:
    def __init__(self):
        self.model = ProductoModel()

    def agregar(self, nombre, precio, stock):
        self.model.agregar_producto(nombre, precio, stock)

    def listar(self):
        return self.model.obtener_productos()

    def eliminar(self, producto_id):
        self.model.eliminar_producto(producto_id)
