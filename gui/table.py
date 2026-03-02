from typing import Any

from PySide6 import QtWidgets
from PySide6.QtGui import QFont
from PySide6.QtWidgets import QHeaderView, QTableWidget, QTableWidgetItem, QVBoxLayout


class TableValue(QtWidgets.QWidget):
    def __init__(self, values: list[dict[str, Any]], decimals: int) -> None:
        super().__init__()

        self.decimals = decimals
        self.table = QTableWidget()

        # Estilo
        font_header = QFont()
        font_header.setPointSize(12)
        font_header.setBold(True)

        font_items = QFont()
        font_items.setPointSize(12)

        self.table.horizontalHeader().setFont(font_header)
        self.table.verticalHeader().setFont(font_header)

        keys_dict: list[str] = list(values[-1])
        column_size_table: int = len(keys_dict)
        row_size_table: int = len(values)

        self.table.setColumnCount(column_size_table)
        self.table.setRowCount(row_size_table)
        self.table.setHorizontalHeaderLabels(keys_dict)

        for i, value in enumerate(values):
            for j, key in enumerate(keys_dict):
                cell = self.transform(value[key])  # ← bug fix: convertir a str
                item = QTableWidgetItem(cell)
                item.setFont(font_items)
                self.table.setItem(i, j, item)

        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.addWidget(self.table)
        self.setLayout(main_layout)

    def transform(self, value: Any) -> str:
        if value is None:
            return "- - -"
        if isinstance(value, float):
            return f"{value:.{self.decimals}f}"
        return str(value)
