from PySide6 import QtCore, QtWidgets
from typing_extensions import Optional

from gui.parameter import (
    BisectionParameter,
    FalsePositionParameter,
    FixedPointParameter,
    NewtonParameter,
    SecantParameter,
)

from .enums import SelectOptions


class StartWindow(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        self.select = QtWidgets.QComboBox(self)
        for option in SelectOptions:
            self.select.addItem(option.text(), userData=option)

        main_layout = QtWidgets.QVBoxLayout()
        main_layout.addWidget(self.select)

        self.widget_parameter = self.actual_parameter()
        main_layout.addWidget(self.widget_parameter)

        self.select.currentIndexChanged.connect(self.update_parameter)

    def update_parameter(self):
        self.widget_parameter = self.actual_parameter()

    def actual_parameter(self) -> QtWidgets.QWidget:
        option = self.select.currentData()
        if option == SelectOptions.newton:
            return NewtonParameter(self)
        elif option == SelectOptions.secant:
            return SecantParameter(self)
        elif option == SelectOptions.false_position:
            return FalsePositionParameter(self)
        elif option == SelectOptions.fixed_point:
            return FixedPointParameter(self)
        elif option == SelectOptions.bisection:
            return BisectionParameter(self)
        raise Exception("Not found exception")

    @QtCore.Slot()
    def magic(self):
        pass
