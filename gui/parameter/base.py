from PySide6.QtCore import Signal
from PySide6.QtWidgets import QWidget

from gui.service import Function

from ..enums import MethodNumericWithTable


class BaseMethodWidget(QWidget):
    method_error = Signal(object, float)
    graphics = Signal(list, list)

    def __init__(self):
        super().__init__(None)

    def emit_signal(self, method: MethodNumericWithTable, margin: float):
        self.method_error.emit(method, margin)

    def emit_graphics(self, functions: list[Function], lines_x: list[float]):
        self.graphics.emit(functions, lines_x)
