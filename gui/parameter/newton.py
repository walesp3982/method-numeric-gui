from PySide6 import QtWidgets
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QGridLayout, QLineEdit, QPushButton

from core import Newton
from gui.service import Function

from ..dialog import ErrorDialog
from ..utils import latex_to_function
from .base import BaseMethodWidget


class NewtonParameter(BaseMethodWidget):
    def __init__(self):
        super().__init__()

        # layout = QVBoxLayout(self)
        layout = QGridLayout()

        layout.setColumnStretch(0, 1)
        layout.setColumnStretch(1, 2)
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.label_x = QtWidgets.QLabel("x: ")
        self.label_fn = QtWidgets.QLabel("fn(x): ")
        self.label_dx = QtWidgets.QLabel("dx(x): ")
        self.label_margin = QtWidgets.QLabel("Margen")
        self.x_value = QLineEdit()
        self.fn_value = QLineEdit()
        self.dx_value = QLineEdit()
        self.margin_value = QLineEdit()

        layout.addWidget(self.label_x, 0, 0)
        layout.addWidget(self.x_value, 0, 1)
        layout.addWidget(self.label_fn, 1, 0)
        layout.addWidget(self.fn_value, 1, 1)
        layout.addWidget(self.label_dx, 2, 0)
        layout.addWidget(self.dx_value, 2, 1)
        layout.addWidget(self.label_margin, 3, 0)
        layout.addWidget(self.margin_value, 3, 1)

        self.button = QPushButton("Calcular")
        layout.addWidget(self.button, 4, 0, 1, 2)
        self.button.clicked.connect(self.on_button_clicked)

        self.setLayout(layout)

    def on_button_clicked(self):
        try:
            x = float(self.x_value.text())
            fn = latex_to_function(self.fn_value.text())
            dx = latex_to_function(self.dx_value.text())
            margin = float(self.margin_value.text())
            method = Newton(x, fn, dx)
            self.emit_signal(method, margin)

        except Exception as err:
            dialog = ErrorDialog(err.__str__())
            dialog.exec()

        # fn_graph = Function("f(x)", self.fn_value.text())
        # dx_graph = Function("d(x)", self.dx_value.text())

        # self.emit_graphics([fn_graph, dx_graph], [float(self.x_value.text())])
