from PySide6.QtCore import Qt
from PySide6.QtWidgets import QGridLayout, QLabel, QLineEdit, QPushButton

from core import FalsePosition

from ..dialog import ErrorDialog
from ..utils import latex_to_function
from .base import BaseMethodWidget


class FalsePositionParameter(BaseMethodWidget):
    def __init__(self):
        super().__init__()
        layout = QGridLayout()

        layout.setColumnStretch(0, 1)
        layout.setColumnStretch(1, 2)
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        self.label_a = QLabel("a")
        self.a_value = QLineEdit()
        layout.addWidget(self.label_a, 0, 0)
        layout.addWidget(self.a_value, 0, 1)

        self.label_b = QLabel("b")
        self.b_value = QLineEdit()
        layout.addWidget(self.label_b, 1, 0)
        layout.addWidget(self.b_value, 1, 1)

        self.label_fn = QLabel("fn(x)")
        self.fn_value = QLineEdit()
        layout.addWidget(self.label_fn, 2, 0)
        layout.addWidget(self.fn_value, 2, 1)

        self.label_margin = QLabel("Margen: ")
        self.margin_value = QLineEdit()
        layout.addWidget(self.label_margin, 3, 0)
        layout.addWidget(self.margin_value, 3, 1)

        self.button = QPushButton("Calcular")
        layout.addWidget(self.button, 4, 0, 1, 2)
        self.button.clicked.connect(self.on_button_clicked)

        self.setLayout(layout)

    def on_button_clicked(self):
        try:
            a = float(self.a_value.text())
            b = float(self.b_value.text())
            fn = latex_to_function(self.fn_value.text())
            margin = float(self.margin_value.text())

            method = FalsePosition(a, b, fn)
            self.emit_signal(method, margin)

        except Exception as err:
            dialog = ErrorDialog(err.__str__())
            dialog.exec()
