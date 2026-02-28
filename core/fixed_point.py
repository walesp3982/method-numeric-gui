from dataclasses import dataclass
from typing import Any, Callable, Generator

from .utils import relative_error


@dataclass
class Interval:
    x: float
    fn: Callable[[float], float]

    @property
    def fn_x(self) -> float:
        return self.fn(self.x)

    @property
    def error(self) -> float:
        return relative_error(self.fn_x, self.x)

    def generate_new_interval(self) -> Interval:
        return Interval(self.fn_x, self.fn)


class FixedPoint:
    intervals: list[Interval]

    def __init__(self, x: float, operator: Callable[[float], float]):
        self.intervals = [Interval(x, operator)]

    def add_interval(self) -> None:
        last_interval = self.intervals[-1]
        self.intervals.append(last_interval.generate_new_interval())

    def iterable(self, margin: float) -> bool:
        last_interval = self.intervals[-1]
        return last_interval.error > margin

    def dict(self) -> Generator[dict[str, Any], Any, Any]:
        for interval in self.intervals:
            yield {
                "error": interval.error,
                "x": interval.x,
                "g(x)": interval.fn_x,
            }
