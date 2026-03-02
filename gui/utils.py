from typing import Callable, cast

from sympy import lambdify, symbols  # type:ignore
from sympy.parsing.latex import parse_latex  # type: ignore


def latex_to_function(latex_exp: str) -> Callable[[float], float]:
    try:
        x = symbols("x")

        expr = parse_latex(latex_exp)  # type: ignore

        return cast(Callable[[float], float], lambdify(x, expr, "math"))
    except Exception as e:
        print(e)
        raise ValueError("Fórmula inválida") from e
