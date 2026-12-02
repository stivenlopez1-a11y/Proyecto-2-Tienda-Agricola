from dataclasses import dataclass
from decimal import Decimal
from Modelo.producto import Producto
from Modelo.validaciones import texto, numero


@dataclass(frozen=True)
class Antibiotico(Producto):
    dosis: Decimal
    tipo_animal: str

    def __post_init__(self):
        super().__post_init__()
        dosis = numero(self.dosis, 'Dosis')
        if not Decimal('400') <= dosis <= Decimal('600'):
            raise ValueError('La dosis debe estar entre 400 y 600 kg.')
        tipo = texto(self.tipo_animal, 'Tipo de animal').lower()
        if tipo not in ('bovinos', 'caprinos', 'porcinos'):
            raise ValueError('Tipo de animal no permitido.')
        object.__setattr__(self, 'dosis', dosis)
        object.__setattr__(self, 'tipo_animal', tipo)

    def categoria(self):
        return 'Antibiótico'
