from PySide6 import QtWidgets
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QGridLayout, QLineEdit, QWidget
from typing_extensions import Optional


class NewtonParameter(QWidget):
    def __init__(self, parent: Optional[QWidget]):
        super().__init__(parent)

        # layout = QVBoxLayout(self)
        layout = QGridLayout(self)

        layout.setColumnStretch(0, 1)
        layout.setColumnStretch(1, 2)
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)
        self.label_x = QtWidgets.QLabel("x: ")
        self.label_fn = QtWidgets.QLabel("fn(x): ")
        self.label_dx = QtWidgets.QLabel("dx(x): ")
        self.x_value = QLineEdit()
        self.fn_value = QLineEdit()
        self.dx_value = QLineEdit()

        layout.addWidget(self.label_x, 0, 0)
        layout.addWidget(self.x_value, 0, 1)
        layout.addWidget(self.label_fn, 1, 0)
        layout.addWidget(self.fn_value, 1, 1)
        layout.addWidget(self.label_dx, 2, 0)
        layout.addWidget(self.dx_value, 2, 1)
        self.setLayout(layout)
