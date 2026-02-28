from typing import Optional

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QGridLayout, QLabel, QLineEdit, QWidget


class FixedPointParameter(QWidget):
    def __init__(self, parent: Optional[QWidget]):
        super().__init__(parent)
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

        self.setLayout(layout)
