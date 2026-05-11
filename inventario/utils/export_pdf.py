
from reportlab.pdfgen import canvas

def exportar_pdf(datos):
    c = canvas.Canvas("exports/productos.pdf")
    y = 800

    c.drawString(100, y, "Reporte Inventario")
    y -= 40

    for fila in datos:
        c.drawString(100, y, str(fila))
        y -= 20

    c.save()
