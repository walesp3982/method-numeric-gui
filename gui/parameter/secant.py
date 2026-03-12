from PySide6.QtCore import Qt
from PySide6.QtWidgets import QGridLayout, QLabel, QLineEdit, QPushButton

from core import Secant

from ..dialog import ErrorDialog
from ..utils import latex_to_function
from .base import BaseMethodWidget


class SecantParameter(BaseMethodWidget):
    def __init__(self):
        super().__init__()
        layout = QGridLayout()

        layout.setColumnStretch(0, 1)
        layout.setColumnStretch(1, 2)
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        self.label_x1 = QLabel("prev x")
        self.x1_value = QLineEdit()
        layout.addWidget(self.label_x1, 0, 0)
        layout.addWidget(self.x1_value, 0, 1)

        self.label_x2 = QLabel("actual x")
        self.x2_value = QLineEdit()
        layout.addWidget(self.label_x2, 1, 0)
        layout.addWidget(self.x2_value, 1, 1)

        self.label_fn = QLabel("fn(x)")
        self.fn_value = QLineEdit()
        layout.addWidget(self.label_fn, 2, 0)
        layout.addWidget(self.fn_value, 2, 1)

        self.label_margin = QLabel("Margin: ")
        self.margin_value = QLineEdit()
        layout.addWidget(self.label_margin, 3, 0)
        layout.addWidget(self.margin_value, 3, 1)

        self.button = QPushButton("Calcular")
        layout.addWidget(self.button, 4, 0, 1, 2)

        self.button.clicked.connect(self.on_button_clicked)
        self.setLayout(layout)
        self.setLayout(layout)

    def on_button_clicked(self):
        try:
            x1 = float(self.x1_value.text())
            x2 = float(self.x2_value.text())

            fn = latex_to_function(self.fn_value.text())
            margin = float(self.margin_value.text())

            method = Secant(x1, x2, fn)

            self.emit_signal(method, margin)
        except Exception as e:
            dialog = ErrorDialog(e.__str__())
            dialog.exec()
