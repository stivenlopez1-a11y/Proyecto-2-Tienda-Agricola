from dataclasses import dataclass
from datetime import date
from Modelo.producto_control import ProductoControl
from Modelo.validaciones import fecha


@dataclass(frozen=True)
class ControlFertilizantes(ProductoControl):
    fecha_ultima_aplicacion: date

    def __post_init__(self):
        super().__post_init__()
        fecha(self.fecha_ultima_aplicacion, 'Fecha de última aplicación')

    def categoria(self):
        return 'Control de fertilizantes'
