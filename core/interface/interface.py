from typing import Any, Generator, Protocol


class GuiTableInterface(Protocol):
    def dict(self) -> Generator[dict[str, Any], Any, Any]: ...


class MethodNumericEquationSolution(Protocol):
    def add_interval(self) -> None: ...

    def iterable(self, margin: float) -> bool: ...
