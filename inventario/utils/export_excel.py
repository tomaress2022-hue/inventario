
from openpyxl import Workbook

def exportar_excel(datos):
    wb = Workbook()
    ws = wb.active
    ws.append(["ID", "Nombre", "Precio", "Stock"])

    for fila in datos:
        ws.append(fila)

    wb.save("exports/productos.xlsx")
