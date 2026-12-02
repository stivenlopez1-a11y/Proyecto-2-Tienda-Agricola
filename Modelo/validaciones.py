from datetime import date
from decimal import Decimal, InvalidOperation


def texto(valor, campo):
    if not isinstance(valor, str) or not valor.strip():
        raise ValueError(f'{campo} es obligatorio y debe ser texto.')
    return valor.strip()


def numero(valor, campo):
    if isinstance(valor, bool) or not isinstance(valor, (int, float, str, Decimal)):
        raise ValueError(f'{campo} debe ser numérico.')
    try:
        resultado = Decimal(str(valor))
    except (InvalidOperation, ValueError):
        raise ValueError(f'{campo} debe ser numérico.') from None
    if not resultado.is_finite():
        raise ValueError(f'{campo} debe ser finito.')
    return resultado


def dias(valor, campo, minimo):
    if type(valor) is not int or valor < minimo:
        raise ValueError(f'{campo} debe ser un entero mayor o igual a {minimo}.')
    return valor


def fecha(valor, campo):
    if type(valor) is not date:
        raise ValueError(f'{campo} es obligatorio y debe ser una fecha.')
    return valor
