import math
from enum import StrEnum


class Sign(StrEnum):
    positive = "+"
    negative = "-"

    @staticmethod
    def create(x: float):
        return Sign.positive if x > 0 else Sign.negative

    def __mul__(self, other: object) -> Sign:
        if isinstance(other, Sign):
            if self == other:
                return Sign.positive
            return Sign.negative
        raise TypeError("Uno de los operadores no tiene el tipo Sign")


def sign_multiple(x: float, y: float) -> Sign:
    """
    !!!Deprecated, usar el operador __mul__ de Sign
    Función que retorna la multiplicación de dos números es positivo
    Devuelva un Sign enum
    """
    return Sign.create(x * y)


def absolute_error(valor_real: float, valor_aprox: float) -> float:
    return math.fabs(valor_aprox - valor_real)


def is_complex(valor_real: float):
    return isinstance(valor_real, complex)


def relative_error(valor_real: float, valor_aprox: float) -> float:
    if is_complex(valor_real) or is_complex(valor_aprox):
        raise Exception("El error dio un número imaginario")
    if valor_real == 0:
        return 1
    return math.fabs(absolute_error(valor_real, valor_aprox) / valor_real)
