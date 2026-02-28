from typing import Optional

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QGridLayout, QLabel, QLineEdit, QWidget


class FalsePositionParameter(QWidget):
    def __init__(self, parent: Optional[QWidget]):
        super().__init__(parent)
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

        self.setLayout(layout)
