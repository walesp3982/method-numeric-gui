from typing import Optional, cast

from PySide6 import QtWidgets

from gui.dialog import ErrorDialog
from gui.parameter import (
    BisectionParameter,
    FalsePositionParameter,
    FixedPointParameter,
    NewtonParameter,
    SecantParameter,
)

from .enums import MethodNumericWithTable, SelectOptions
from .graphics import Graphics
from .parameter.base import BaseMethodWidget
from .service import Function, MethodService
from .table import TableValue


class StartWindow(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()

        # Opciones de métodos
        self.select = QtWidgets.QComboBox(self)
        for option in SelectOptions:
            self.select.addItem(option.text(), userData=option)

        main_layout = QtWidgets.QVBoxLayout()
        main_layout.addWidget(self.select)

        # Agregamos las ventanas donde están los parámetros
        self.stack = QtWidgets.QStackedWidget()

        self.widgets_map = {
            SelectOptions.fixed_point: FixedPointParameter(),
            SelectOptions.newton: NewtonParameter(),
            SelectOptions.secant: SecantParameter(),
            SelectOptions.false_position: FalsePositionParameter(),
            SelectOptions.bisection: BisectionParameter(),
        }

        for widget in self.widgets_map.values():
            self.stack.addWidget(widget)

        # Nota: Agregamos los canales
        for i in range(self.stack.count()):
            widget: BaseMethodWidget = cast(BaseMethodWidget, self.stack.widget(i))
            widget.method_error.connect(self.handle_result)
            widget.graphics.connect(self.handle_graphics)

        main_layout.addWidget(self.stack)

        self.select.currentIndexChanged.connect(self.change_method)
        self.setLayout(main_layout)

        # Agregamos la ventana emergente
        self.table: Optional[TableValue] = None

    def change_method(self, index: int):
        option: SelectOptions = self.select.itemData(index)

        widget = self.widgets_map[option]
        self.stack.setCurrentWidget(widget)

    def handle_result(self, method: MethodNumericWithTable, margin: float):
        service = MethodService(method, margin)

        try:
            service.calculate()

            table_data = service.generate_table()
        except Exception as e:
            dialog = ErrorDialog(e.__str__())
            print(e)
            dialog.exec()
            return

        if self.table is not None:
            print("Creando table")
            self.table.close()

        self.table = TableValue(table_data, 5)
        self.table.show()
        self.table.raise_()
        self.table.activateWindow()

    def handle_graphics(self, functions: list[Function], lines_x: list[float]):
        service = Graphics(functions, lines_x)
        service.graph()
