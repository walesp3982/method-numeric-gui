import sys

import qdarktheme  # type: ignore
from PySide6 import QtWidgets
from PySide6.QtGui import QFont

from gui.main import StartWindow

if __name__ == "__main__":
    app = QtWidgets.QApplication([])
    app.setFont(QFont("Arial", 15))
    qdarktheme.setup_theme()

    widget = StartWindow()
    widget.resize(400, 400)
    widget.show()

    sys.exit(app.exec())
