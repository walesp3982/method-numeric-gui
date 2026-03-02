# TODO: Refactoring into core
from dataclasses import dataclass
from typing import Any

from sympy.plotting.backends.matplotlibbackend.matplotlib import Callable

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
