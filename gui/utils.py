import math
from typing import Callable, cast

from sympy import E, N, cos, lambdify, pi, sin, symbols, tan  # type:ignore
from sympy.parsing.latex import parse_latex  # type: ignore

_modules = [{"pi": math.pi, "e": math.e}, "math"]


def latex_to_function(latex_exp: str) -> Callable[[float], float]:
    try:
        x = symbols("x")
        e = symbols("e")
        pi_symbol = symbols("pi")
        expr = parse_latex(latex_exp)  # type: ignore
        expr = expr.subs(e, E)  # type:ignore
        expr = expr.subs(pi_symbol, N(pi))  # type:ignore
        return cast(Callable[[float], float], lambdify(x, expr, _modules))  # type: ignore
    except Exception as err:
        print(err)
        raise ValueError("Fórmula inválida") from err
