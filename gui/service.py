# TODO: Refactoring into core
from dataclasses import dataclass
from typing import Any, cast

import matplotlib.pyplot as plt
import numpy as np
from sympy import lambdify, symbols  # type: ignore
from sympy.parsing.latex import parse_latex  # type: ignore
from sympy.plotting.backends.matplotlibbackend.matplotlib import (  # type: ignore
    Callable,
)

from .enums import MethodNumericWithTable


@dataclass
class MethodService:
    method: MethodNumericWithTable
    margin: float

    def calculate(self) -> None:
        print(self.margin)
        while self.method.iterable(self.margin):
            self.method.add_interval()

    def generate_table(self) -> list[dict[str, Any]]:
        return list(self.method.dict())


@dataclass
class Function:
    name: str
    latex: str

    @property
    def fn(self) -> Callable[[np.ndarray], np.ndarray]:
        x = symbols("x")
        expr = parse_latex(self.latex)  # type: ignore

        func: Callable[[np.ndarray], np.ndarray] = cast(
            Callable[[np.ndarray], np.ndarray], lambdify(x, expr, modules="numpy")
        )

        return func

    def get_vectorize(self):
        return np.vectorize(self.fn)


COLORS = ["red", "yellow", "blue", "green", "pink"]


def getColor(index: int) -> str:
    return COLORS[index % len(COLORS)]


@dataclass
class ServiceGraphics:
    functions: list[Function]
    lines_x: list[float]

    def generate_graphics(self):
        fig, ax = plt.subplots()  # type: ignore[reportUnknownVariableType]
        x_vals = np.linspace(-10, 10, 500)
        for i, function in enumerate(self.functions):
            y_vals: np.ndarray = function.fn(x_vals)
            ax.plot(x_vals, y_vals, label=function.name, color=getColor(i))  # type: ignore

        for i, lines in enumerate(self.lines_x):
            ax.axvline(lines, color=getColor(i))  # type: ignore

        ax.legend()  # type: ignore
        ax.grid(True)  # type: ignore
        return fig
