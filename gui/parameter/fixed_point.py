from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QGridLayout,
    QLabel,
    QLineEdit,
    QPushButton,
)

from core import FixedPoint
from gui.parameter.base import BaseMethodWidget

from ..dialog import ErrorDialog
from ..utils import latex_to_function


class FixedPointParameter(BaseMethodWidget):
    def __init__(self):
        super().__init__()
        layout = QGridLayout(self)

        layout.setColumnStretch(0, 1)
        layout.setColumnStretch(1, 2)
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        self.label_x = QLabel("x")
        self.x_value = QLineEdit()
        layout.addWidget(self.label_x, 0, 0)
        layout.addWidget(self.x_value, 0, 1)

        self.label_fn = QLabel("fn(x)")
        self.fn_value = QLineEdit()
        layout.addWidget(self.label_fn, 1, 0)
        layout.addWidget(self.fn_value, 1, 1)

        self.label_margin = QLabel("Margin: ")
        self.margin_value = QLineEdit()
        layout.addWidget(self.label_margin, 2, 0)
        layout.addWidget(self.margin_value, 2, 1)

        self.button = QPushButton("Calcular")
        layout.addWidget(self.button, 3, 0, 1, 2)

        self.button.clicked.connect(self.on_button_clicked)
        self.setLayout(layout)

    def on_button_clicked(self):
        try:
            x = float(self.x_value.text())
            fn = latex_to_function(self.fn_value.text())
            margin = float(self.margin_value.text())

            method = FixedPoint(x, fn)

            self.emit_signal(method, margin)
        except Exception as e:
            print(e)
            dialog = ErrorDialog(e.__str__())
            dialog.exec()

        # x = float(self.x_value.text())
        # fn = latex_to_function(self.fn_value.text())
        # margin = float(self.margin_value.text())
        # method = FixedPoint(x, fn)
        # self.emit_signal(method, margin)
