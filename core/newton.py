from dataclasses import dataclass
from typing import Any, Callable, Generator

from core.utils import relative_error


@dataclass
class Interval:
    x: float
    fn: Callable[[float], float]
    dx: Callable[[float], float]

    @property
    def fn_x(self):
        return self.fn(self.x)

    @property
    def dx_x(self):
        return self.dx(self.x)

    @property
    def next_x(self):
        return self.x - (self.fn_x / self.dx_x)

    @property
    def error(self):
        return relative_error(self.next_x, self.x)

    def generate_new_interval(self) -> Interval:
        return Interval(self.next_x, self.fn, self.dx)


class Newton:
    intervals: list[Interval]

    def __init__(
        self, x: float, fn: Callable[[float], float], dx: Callable[[float], float]
    ) -> None:
        interval = Interval(x, fn, dx)
        self.intervals = [interval]

    def add_interval(self) -> None:
        interval = self.intervals[-1]
        self.intervals.append(interval.generate_new_interval())

    def iterable(self, margin: float) -> bool:
        last_interval = self.intervals[-1]
        print(last_interval.error > margin)
        return last_interval.error > margin

    def dict(self) -> Generator[dict[str, Any], Any, Any]:
        for interval in self.intervals:
            yield {"x_n": interval.x, "x_n+1": interval.next_x, "error": interval.error}
