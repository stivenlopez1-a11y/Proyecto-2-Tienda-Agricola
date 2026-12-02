from dataclasses import dataclass
from Modelo.producto_control import ProductoControl
from Modelo.validaciones import dias


@dataclass(frozen=True)
class ControlPlagas(ProductoControl):
    periodo_carencia: int

    def __post_init__(self):
        super().__post_init__()
        dias(self.periodo_carencia, 'Periodo de carencia', 0)

    def categoria(self):
        return 'Control de plagas'
