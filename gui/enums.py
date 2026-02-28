from enum import StrEnum
from typing import Protocol

from core.interface import GuiTableInterface, MethodNumericEquationSolution


class MethodNumericWithTable(
    GuiTableInterface, MethodNumericEquationSolution, Protocol
):
    pass


class SelectOptions(StrEnum):
    fixed_point = "punto_fijo"
    newton = "newton"
    secant = "secant"
    false_position = "posicion"
    bisection = "bisection"

    def text(self):
        match self:
            case SelectOptions.fixed_point:
                return "Método del Punto Fijo"
            case SelectOptions.newton:
                return "Método de Newton-Raphson"
            case SelectOptions.secant:
                return "Método de la Secante"
            case SelectOptions.false_position:
                return "Método de la falsa posición"
            case SelectOptions.bisection:
                return "Método de la bisection"
