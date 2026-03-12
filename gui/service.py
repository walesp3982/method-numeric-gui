# TODO: Refactoring into core
# Chale no lo refactorizé
from dataclasses import dataclass
from typing import Any, cast

import numpy as np
import plotly.graph_objects as go  # type: ignore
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


COLORS = ["red", "blue", "purple", "green", "brown"]


def getColor(index: int) -> str:
    return COLORS[index % len(COLORS)]


@dataclass
class ServiceGraphics:
    functions: list[Function]
    lines_x: list[float]

    def generate_graphics(self):
        fig = go.Figure()
        x_vals = np.linspace(-10, 10, 500)
        for i, function in enumerate(self.functions):
            y_vals: np.ndarray = function.fn(x_vals)
            fig.add_trace(  # type:ignore
                go.Scatter(
                    x=x_vals,
                    y=y_vals,
                    name=function.name,
                    line=dict(color=getColor(i), width=2),
                )
            )

        for i, lines in enumerate(self.lines_x):
            fig.add_vline(  # type: ignore
                x=lines,
                line_color=getColor(i),
                annotation_text=f"x = {lines}",
                annotation_position="top right",
                annotation_font=dict(color="red"),
            )

        fig.update_layout(  # type: ignore
            # --- Título ---
            title=dict(
                text="Título de la gráfica",
                font=dict(size=20, color="white"),
                x=0.5,  # centrado
                xanchor="center",
            ),
            # --- Fondo ---
            plot_bgcolor="#1E1E2E",  # fondo del área de la gráfica
            paper_bgcolor="#13131F",  # fondo exterior
            # --- Ejes ---
            xaxis=dict(
                dtick=1,
                title="Eje X",
                color="white",
                gridcolor="#2E2E3E",
                zerolinecolor="#555",
                zerolinewidth=1.5,
                showgrid=True,
                minor=dict(
                    dtick=0.1,
                    showgrid=True,
                    gridcolor="rgba(180,180,180,0.3)",
                    gridwidth=0.3,
                ),
            ),
            yaxis=dict(
                title="Eje Y",
                color="white",
                gridcolor="#2E2E3E",
                zerolinecolor="#555",
                zerolinewidth=1.5,
                showgrid=True,
                range=[-10, 10],
                minor=dict(
                    dtick=0.1,
                    showgrid=True,
                    gridcolor="rgba(180,180,180,0.3)",
                    gridwidth=0.1,
                ),
            ),
            # --- Leyenda ---
            legend=dict(
                bgcolor="#1E1E2E",
                bordercolor="#444",
                borderwidth=1,
                font=dict(color="white"),
            ),
            # --- Hover ---
            hovermode="x unified",  # muestra todos los valores en x al hacer hover
            hoverlabel=dict(bgcolor="#2E2E3E", font=dict(color="white")),
            # --- Márgenes ---
            margin=dict(l=50, r=30, t=60, b=50),
            # --- Fuente global ---
            font=dict(family="Segoe UI, sans-serif", color="white"),
        )

        return fig
