from copy import deepcopy
from datetime import date
from decimal import Decimal
from dataclasses import dataclass, field
from Modelo.producto import Producto
from Modelo.antibiotico import Antibiotico
from Modelo.control_plagas import ControlPlagas
from Modelo.control_fertilizantes import ControlFertilizantes
from Modelo.validaciones import fecha as validar_fecha


@dataclass(frozen=True)
class Factura:
    fecha: date
    productos: tuple[Producto, ...]
    valor_total: Decimal = field(init=False)

    def __post_init__(self):
        validar_fecha(self.fecha, 'Fecha de factura')
        if not isinstance(self.productos, (list, tuple)) or not self.productos:
            raise ValueError('La factura requiere al menos un producto.')
        permitidos = (ControlPlagas, ControlFertilizantes, Antibiotico)
        if any(not isinstance(p, permitidos) for p in self.productos):
            raise ValueError('La factura contiene un producto no permitido.')
        # Cada factura posee sus propias instancias de los productos comprados.
        productos = tuple(deepcopy(p) for p in self.productos)
        object.__setattr__(self, 'productos', productos)
        total = sum((p.precio for p in productos), Decimal('0'))
        object.__setattr__(self, 'valor_total', total)
