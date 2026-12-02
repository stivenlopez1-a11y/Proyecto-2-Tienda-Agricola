from abc import ABC, abstractmethod
from dataclasses import dataclass
from decimal import Decimal
from Modelo.validaciones import texto, numero


@dataclass(frozen=True)
class Producto(ABC):
    nombre: str
    precio: Decimal

    def __post_init__(self):
        object.__setattr__(self, 'nombre', texto(self.nombre, 'Nombre'))
        precio = numero(self.precio, 'Precio')
        if precio <= 0:
            raise ValueError('El precio debe ser mayor que cero.')
        object.__setattr__(self, 'precio', precio)

    @abstractmethod
    def categoria(self):
        """Identifica la categoría concreta del producto."""
