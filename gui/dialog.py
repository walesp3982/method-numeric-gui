from PySide6.QtWidgets import QDialog, QLabel, QPushButton, QVBoxLayout


class ErrorDialog(QDialog):
    def __init__(self, message: str):
        super().__init__()
        self.setWindowTitle("Error")

        layout = QVBoxLayout()
        label = QLabel(message)
        layout.addWidget(label)

        ok_button = QPushButton("OK")
        ok_button.clicked.connect(self.accept)
        layout.addWidget(ok_button)

        self.setLayout(layout)
