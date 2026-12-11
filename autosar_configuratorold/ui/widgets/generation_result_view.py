"""Generation Result navigator widget showing summary metrics and generated artifacts."""

from pathlib import Path
from typing import Dict, List, Optional, Tuple

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QColor
from PySide6.QtWidgets import (
    QFrame,
    QLabel,
    QLineEdit,
    QTreeWidget,
    QTreeWidgetItem,
    QVBoxLayout,
    QWidget,
)


class GenerationResultWidget(QWidget):
    """Displays last code-generation summary and browsable generated artifact tree."""

    file_open_requested = Signal(str)  # absolute file path

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._output_dir: Optional[Path] = None
        self._files: List[Tuple[str, str, int]] = []  # (rel_path, abs_path, size_bytes)
        self._setup_ui()

    def _setup_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(4, 4, 4, 4)
        layout.setSpacing(6)

        self.summary_card = QFrame()
        self.summary_card.setObjectName("GenResultCard")
        card_layout = QVBoxLayout(self.summary_card)
        card_layout.setContentsMargins(8, 6, 8, 6)
        card_layout.setSpacing(2)

        self.status_label = QLabel("No generation executed yet")
        font = self.status_label.font()
        font.setBold(True)
        self.status_label.setFont(font)
        card_layout.addWidget(self.status_label)

        self.metrics_label = QLabel("Run Generate (Ctrl+G) to inspect generated artifacts.")
        self.metrics_label.setWordWrap(True)
        card_layout.addWidget(self.metrics_label)

        layout.addWidget(self.summary_card)

        self.filter_input = QLineEdit()
        self.filter_input.setPlaceholderText("Filter generated files...")
        self.filter_input.setClearButtonEnabled(True)
        self.filter_input.textChanged.connect(self._render_files)
        layout.addWidget(self.filter_input)

        self.file_tree = QTreeWidget()
        self.file_tree.setHeaderLabels(["Generated Artifacts", "Size"])
        self.file_tree.setAlternatingRowColors(True)
        self.file_tree.itemDoubleClicked.connect(self._on_item_double_clicked)
        layout.addWidget(self.file_tree, 1)

    def set_result(
        self,
        output_dir: Optional[Path],
        *,
        generated: List[str],
        skipped: List[str],
        failed: List[Tuple[str, str]],
        duration_s: float = 0.0,
    ) -> None:
        """Update summary banner and scan output_dir for generated artifacts."""
        self._output_dir = Path(output_dir) if output_dir else None

        if failed:
            self.status_label.setText(f"⚠️ Generation finished with {len(failed)} failure(s)")
            self.status_label.setStyleSheet("color: #b00020;")
        elif generated:
            self.status_label.setText("✔ Last Generation Succeeded")
            self.status_label.setStyleSheet("color: #1b7f37;")
        else:
            self.status_label.setText("⏩ Generation Skipped (No Templates)")
            self.status_label.setStyleSheet("color: #a65e00;")

        out_text = str(self._output_dir) if self._output_dir else "(none)"
        self.metrics_label.setText(
            f"Duration: {duration_s:.2f}s · Generated: {len(generated)} · "
            f"Skipped: {len(skipped)} · Failed: {len(failed)}\n"
            f"Output: {out_text}"
        )

        self._scan_output_files()
        self._render_files()

    def clear_result(self) -> None:
        """Reset panel state (e.g., when switching projects)."""
        self._output_dir = None
        self._files = []
        self.status_label.setText("No generation executed yet")
        self.status_label.setStyleSheet("")
        self.metrics_label.setText("Run Generate (Ctrl+G) to inspect generated artifacts.")
        self.file_tree.clear()

    def _scan_output_files(self) -> None:
        files: List[Tuple[str, str, int]] = []
        if self._output_dir and self._output_dir.exists() and self._output_dir.is_dir():
            for p in sorted(self._output_dir.rglob("*")):
                if p.is_file():
                    try:
                        rel = str(p.relative_to(self._output_dir))
                    except ValueError:
                        rel = p.name
                    try:
                        size = p.stat().st_size
                    except OSError:
                        size = 0
                    files.append((rel, str(p), size))
                    if len(files) >= 1500:
                        break
        self._files = files

    def _render_files(self) -> None:
        self.file_tree.clear()
        kw = self.filter_input.text().strip().lower()
        groups: Dict[str, QTreeWidgetItem] = {}

        for rel, abs_path, size in self._files:
            if kw and kw not in rel.lower():
                continue
            parts = Path(rel).parts
            group_name = parts[0] if len(parts) > 1 else "(root)"
            leaf_name = "/".join(parts[1:]) if len(parts) > 1 else parts[0]

            parent_item = groups.get(group_name)
            if parent_item is None:
                parent_item = QTreeWidgetItem([group_name, ""])
                font = parent_item.font(0)
                font.setBold(True)
                parent_item.setFont(0, font)
                self.file_tree.addTopLevelItem(parent_item)
                parent_item.setExpanded(True)
                groups[group_name] = parent_item

            size_txt = f"{size / 1024:.1f} KB" if size >= 1024 else f"{size} B"
            child = QTreeWidgetItem([f"📄 {leaf_name}", size_txt])
            child.setData(0, Qt.UserRole, abs_path)
            child.setToolTip(0, abs_path)
            parent_item.addChild(child)

        for grp_name, grp_item in groups.items():
            grp_item.setText(0, f"{grp_name} ({grp_item.childCount()})")

        if not self._files and self._output_dir is not None:
            empty_item = QTreeWidgetItem(["(No files found in output directory)", ""])
            empty_item.setForeground(0, QColor("#59606b"))
            self.file_tree.addTopLevelItem(empty_item)

    def _on_item_double_clicked(self, item: QTreeWidgetItem, _col: int) -> None:
        abs_path = item.data(0, Qt.UserRole)
        if abs_path:
            self.file_open_requested.emit(str(abs_path))
