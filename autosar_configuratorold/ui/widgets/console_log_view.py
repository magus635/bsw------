"""Console / Workflow Log view for the bottom auxiliary dock area."""

from datetime import datetime
from typing import Dict, List, Optional

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor
from PySide6.QtWidgets import (
    QComboBox,
    QFrame,
    QHBoxLayout,
    QHeaderView,
    QLineEdit,
    QPushButton,
    QTreeWidget,
    QTreeWidgetItem,
    QVBoxLayout,
    QWidget,
)


class ConsoleLogView(QWidget):
    """Structured workflow & console log viewer with level/keyword filtering."""

    MAX_ENTRIES = 1000

    _LEVEL_COLORS = {
        "INFO": "#59606b",
        "SUCCESS": "#1b7f37",
        "WARNING": "#a65e00",
        "ERROR": "#b00020",
    }

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.entries: List[Dict[str, str]] = []
        self._setup_ui()

    def _setup_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(2, 2, 2, 2)
        layout.setSpacing(2)

        toolbar = QFrame()
        toolbar.setObjectName("ConsoleLogToolbar")
        tb_layout = QHBoxLayout(toolbar)
        tb_layout.setContentsMargins(4, 2, 4, 2)
        tb_layout.setSpacing(6)

        self.level_combo = QComboBox()
        self.level_combo.addItems(["All", "INFO", "SUCCESS", "WARNING", "ERROR"])
        self.level_combo.currentTextChanged.connect(self._refresh_view)
        tb_layout.addWidget(self.level_combo)

        self.filter_input = QLineEdit()
        self.filter_input.setPlaceholderText("Filter workflow logs...")
        self.filter_input.setClearButtonEnabled(True)
        self.filter_input.textChanged.connect(self._refresh_view)
        tb_layout.addWidget(self.filter_input, 1)

        self.clear_btn = QPushButton("Clear")
        self.clear_btn.clicked.connect(self.clear_logs)
        tb_layout.addWidget(self.clear_btn)

        layout.addWidget(toolbar)

        self.log_tree = QTreeWidget()
        self.log_tree.setHeaderLabels(["Time", "Level", "Source", "Message"])
        self.log_tree.setRootIsDecorated(False)
        self.log_tree.setAlternatingRowColors(True)

        header = self.log_tree.header()
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.Stretch)

        layout.addWidget(self.log_tree)

    def append_log(self, level: str, source: str, message: str) -> None:
        """Append a log entry and refresh the filtered tree."""
        norm_level = (level or "INFO").strip().upper()
        if norm_level not in self._LEVEL_COLORS:
            norm_level = "INFO"
        entry = {
            "time": datetime.now().strftime("%H:%M:%S"),
            "level": norm_level,
            "source": str(source or "System"),
            "message": str(message or ""),
        }
        self.entries.append(entry)
        if len(self.entries) > self.MAX_ENTRIES:
            self.entries = self.entries[-self.MAX_ENTRIES :]
        if self._entry_matches(entry):
            self._append_tree_item(entry)
            self.log_tree.scrollToBottom()

    def clear_logs(self) -> None:
        """Remove all recorded log entries."""
        self.entries.clear()
        self.log_tree.clear()

    def _entry_matches(self, entry: Dict[str, str]) -> bool:
        selected_level = self.level_combo.currentText()
        if selected_level != "All" and entry["level"] != selected_level:
            return False
        kw = self.filter_input.text().strip().lower()
        if kw:
            haystack = f"{entry['source']} {entry['message']} {entry['level']}".lower()
            if kw not in haystack:
                return False
        return True

    def _append_tree_item(self, entry: Dict[str, str]) -> None:
        item = QTreeWidgetItem([entry["time"], entry["level"], entry["source"], entry["message"]])
        color_hex = self._LEVEL_COLORS.get(entry["level"])
        if color_hex:
            item.setForeground(1, QColor(color_hex))
        self.log_tree.addTopLevelItem(item)

    def _refresh_view(self) -> None:
        self.log_tree.clear()
        for entry in self.entries:
            if self._entry_matches(entry):
                self._append_tree_item(entry)
