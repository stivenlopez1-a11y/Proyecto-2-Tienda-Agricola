from datetime import date
from Modelo.factura import Factura
from Modelo.producto import Producto
from Modelo.validaciones import texto


class Cliente:
    def __init__(self, nombre: str, cedula: str):
        self._nombre = texto(nombre, 'Nombre del cliente')
        self._cedula = texto(cedula, 'Cédula')
        self._facturas: list[Factura] = []

    @property
    def nombre(self):
        return self._nombre

    @property
    def cedula(self):
        return self._cedula

    @property
    def facturas(self):
        return tuple(self._facturas)

    def comprar(self, fecha: date, productos: list[Producto]) -> Factura:
        factura = Factura(fecha, productos)
        self._facturas.append(factura)
        return factura
