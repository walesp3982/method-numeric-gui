from PySide6.QtCore import Qt
from PySide6.QtWidgets import QGridLayout, QLabel, QLineEdit, QWidget


class SecantParameter(QWidget):
    def __init__(self, parent: QWidget):
        super().__init__(parent)
        layout = QGridLayout()

        layout.setColumnStretch(0, 1)
        layout.setColumnStretch(1, 2)
        layout.setAlignment(Qt.AlignmentFlag.AlignTop)

        self.label_x1 = QLabel("x1")
        self.x1_value = QLineEdit()
        layout.addWidget(self.label_x1, 0, 0)
        layout.addWidget(self.x1_value, 0, 1)

        self.label_x2 = QLabel("x2")
        self.x2_value = QLineEdit()
        layout.addWidget(self.label_x2, 1, 0)
        layout.addWidget(self.x2_value, 1, 1)

        self.label_fn = QLabel("fn(x)")
        self.fn_value = QLineEdit()
        layout.addWidget(self.label_fn, 2, 0)
        layout.addWidget(self.fn_value, 2, 1)

        self.setLayout(layout)
