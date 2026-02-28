from typing import Any

from PySide6 import QtWidgets
from PySide6.QtWidgets import QTableWidget, QTableWidgetItem


class TableValue(QtWidgets.QWidget):
    def __init__(self, values: list[dict[str, Any]], decimals: int) -> None:
        super().__init__()

        self.table = QTableWidget()

        keys_dict: list[str] = list(values[-1])

        column_size_table: int = len(keys_dict)
        self.table.setColumnCount(column_size_table)

        row_size_table: int = len(values)
        self.table.setRowCount(row_size_table)

        self.table.setHorizontalHeaderLabels(keys_dict)

        for i, value in enumerate(values):
            rows: list[QTableWidgetItem] = []
            for key in keys_dict:
                item = QTableWidgetItem(value[key])
                rows.append(item)

            for j, item in enumerate(rows):
                self.table.setItem(i, j, item)
