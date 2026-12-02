from dataclasses import dataclass
from Modelo.producto import Producto
from Modelo.validaciones import texto, dias


@dataclass(frozen=True)
class ProductoControl(Producto):
    registro_ica: str
    frecuencia_aplicacion: int

    def __post_init__(self):
        super().__post_init__()
        object.__setattr__(self, 'registro_ica', texto(self.registro_ica, 'Registro ICA'))
        dias(self.frecuencia_aplicacion, 'Frecuencia de aplicación', 1)
