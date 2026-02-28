from dataclasses import dataclass
from typing import Any, Callable, Generator, Optional

from . import exceptions
from .utils import Sign, relative_error


@dataclass
class Interval:
    a: float
    b: float
    fn: Callable[[float], float]

    @property
    def c(self) -> float:
        return (self.a * self.fn_b - self.b * self.fn_a) / (self.fn_b - self.fn_a)

    @property
    def fn_a(self) -> float:
        return self.fn(self.a)

    @property
    def fn_b(self) -> float:
        return self.fn(self.b)

    @property
    def fn_c(self) -> float:
        return self.fn(self.c)

    @property
    def sign_fn_a(self) -> Sign:
        return Sign.create(self.fn_a)

    @property
    def sign_fn_b(self) -> Sign:
        return Sign.create(self.fn_b)

    @property
    def sign_fn_c(self) -> Sign:
        return Sign.create(self.fn_c)

    def generate_new_interval(self) -> tuple[Interval, float]:
        if self.sign_fn_c * self.sign_fn_a == Sign.negative:
            error = relative_error(self.c, self.b)
            return (Interval(self.a, self.c, self.fn), error)

        if self.sign_fn_c * self.sign_fn_b == Sign.negative:
            error = relative_error(self.c, self.a)
            return (Interval(self.c, self.b, self.fn), error)

        raise exceptions.IntervalIncorrectError(self.a, self.b)


class FalsePosition:
    intervals: list[Interval]
    errors: list[float]  # Relative error

    def __init__(
        self, first_a: float, first_b: float, function: Callable[[float], float]
    ):
        self.intervals = [Interval(first_a, first_b, function)]
        self.errors = []

    def add_interval(self):
        interval = self.intervals[-1]

        (new_interval, error) = interval.generate_new_interval()
        self.intervals.append(new_interval)
        self.errors.append(error)

    def last_error(self) -> Optional[float]:
        try:
            return self.errors[-1]
        except IndexError:
            return None

    def iterable(self, margin: float) -> bool:
        error = self.last_error()
        if not error:
            return True
        return error > margin

    def getTableValue(self) -> Generator[tuple[Interval, Optional[float]], None, None]:
        i = 0
        while i < len(self.intervals):
            if i == 0:
                yield (self.intervals[i], None)
            else:
                yield (self.intervals[i], self.errors[i - 1])
            i = i + 1

    def dict(self) -> Generator[dict[str, Any], Any, Any]:
        for interval, error in self.getTableValue():
            yield {
                "error": error,
                "a": interval.a,
                "b": interval.b,
                "c": interval.c,
                "f(a)": interval.sign_fn_a,
                "f(b)": interval.sign_fn_b,
                "f(c)": interval.sign_fn_c,
                "f(a)*f(c)": interval.sign_fn_a * interval.sign_fn_c,
                "f(b)*f(c)": interval.sign_fn_b * interval.sign_fn_c,
            }
