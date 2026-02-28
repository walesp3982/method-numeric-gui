from dataclasses import dataclass
from typing import Any, Callable, Generator

from core.utils import relative_error


@dataclass
class Interval:
    x: float
    prev_x: float
    fn: Callable[[float], float]

    @property
    def fn_x(self):
        return self.fn(self.x)

    @property
    def fn_prev_x(self):
        return self.fn(self.prev_x)

    @property
    def next_x(self) -> float:
        return self.x - self.fn_x * (
            (self.x - self.prev_x) / (self.fn_x - self.fn_prev_x)
        )

    @property
    def error(self) -> float:
        return relative_error(self.next_x, self.x)

    def generate_new_interval(self) -> Interval:
        return Interval(x=self.next_x, prev_x=self.x, fn=self.fn)


class Secant:
    intervals: list[Interval]

    def __init__(
        self,
        x1: float,
        x2: float,
        fn: Callable[[float], float],
    ) -> None:
        interval = Interval(x=x1, prev_x=x2, fn=fn)
        self.intervals = [interval]

    def add_interval(self) -> None:
        interval = self.intervals[-1]
        self.intervals.append(interval.generate_new_interval())

    def iterable(self, margin: float) -> bool:
        last_interval = self.intervals[-1]
        return last_interval.error > margin

    def dict(self) -> Generator[dict[str, Any], Any, Any]:
        for interval in self.intervals:
            yield {"x_n": interval.x, "x_n+1": interval.next_x, "error": interval.error}
