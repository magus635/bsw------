"""Lightweight dialog for one-step DaVinci .dpa + external EB MCAL joint import."""
from pathlib import Path
from typing import Optional, Set

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QAbstractItemView,
    QCheckBox,
    QDialog,
    QDialogButtonBox,
    QFileDialog,
    QFormLayout,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from ...core.davinci_eb_discovery import JointImportDiscovery, discover_davinci_eb_inputs


class DaVinciJointImportDialog(QDialog):
    """Unified dialog displaying detected SIP / EB plugin / EB value dirs and checkable modules."""

    def __init__(
        self,
        dpa_path: Path,
        parent=None,
        *,
        has_existing_eb: bool = False,
        discovery: Optional[JointImportDiscovery] = None,
    ):
        super().__init__(parent if isinstance(parent, QWidget) else None)
        self.dpa_path = Path(dpa_path)
        self.has_existing_eb = has_existing_eb
        self.discovery: Optional[JointImportDiscovery] = None

        self.setWindowTitle("DaVinci + EB 联合导入")
        self.resize(860, 560)

        layout = QVBoxLayout(self)

        intro = QLabel(
            f"工程：{self.dpa_path.name}\n"
            "已自动探测相邻的 EB 插件定义目录、EB 值文件目录与构建启用线索。请核对路径并勾选要一并导入的 EB 模块。"
        )
        intro.setWordWrap(True)
        layout.addWidget(intro)

        form = QFormLayout()

        self.sip_edit = QLineEdit()
        self.plugins_edit = QLineEdit()
        self.values_edit = QLineEdit()

        form.addRow("SIP 根目录：", self._path_row(self.sip_edit, "选择 SIP 根目录"))
        form.addRow("EB 插件定义目录：", self._path_row(self.plugins_edit, "选择 EB 插件定义目录"))
        form.addRow("EB 值文件目录：", self._path_row(self.values_edit, "选择 EB 值文件目录 (.epc/.xdm)"))
        layout.addLayout(form)

        action_row = QHBoxLayout()
        self.rescan_btn = QPushButton("重新扫描")
        self.rescan_btn.clicked.connect(self.rescan)
        action_row.addWidget(self.rescan_btn)

        self.select_all_btn = QPushButton("全选")
        self.select_all_btn.clicked.connect(lambda: self._set_all_checked(True))
        action_row.addWidget(self.select_all_btn)

        self.select_none_btn = QPushButton("全不选")
        self.select_none_btn.clicked.connect(lambda: self._set_all_checked(False))
        action_row.addWidget(self.select_none_btn)

        action_row.addStretch()
        if self.has_existing_eb:
            self.reuse_eb_cb = QCheckBox("沿用工程已有 EB 库")
            self.reuse_eb_cb.setChecked(True)
            action_row.addWidget(self.reuse_eb_cb)
        else:
            self.reuse_eb_cb = None
        layout.addLayout(action_row)

        self.warning_label = QLabel()
        self.warning_label.setWordWrap(True)
        self.warning_label.setStyleSheet("color: #c27803;")
        layout.addWidget(self.warning_label)

        self.mixed_warning_label = QLabel()
        self.mixed_warning_label.setWordWrap(True)
        self.mixed_warning_label.setStyleSheet("color: #b45309; font-weight: bold;")
        self.mixed_warning_label.setVisible(False)
        layout.addWidget(self.mixed_warning_label)

        self.table = QTableWidget(0, 7)
        self.table.setHorizontalHeaderLabels(
            ["导入", "模块名", "动作", "构建启用", "DaVinci", "EB 值来源", "定义状态"]
        )
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.itemChanged.connect(
            lambda _item: (self._update_table_actions(), self._update_mixed_source_warning())
        )
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(4, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(5, QHeaderView.Stretch)
        header.setSectionResizeMode(6, QHeaderView.Stretch)
        layout.addWidget(self.table, 1)

        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.button(QDialogButtonBox.Ok).setText("确认导入")
        buttons.button(QDialogButtonBox.Cancel).setText("取消")
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)

        initial = discovery if discovery is not None else discover_davinci_eb_inputs(self.dpa_path)
        self._apply_discovery(initial)

    def _path_row(self, line_edit: QLineEdit, title: str) -> QHBoxLayout:
        row = QHBoxLayout()
        row.addWidget(line_edit, 1)
        btn = QPushButton("浏览...")
        btn.clicked.connect(lambda: self._browse_dir(line_edit, title))
        row.addWidget(btn)
        return row

    def _browse_dir(self, line_edit: QLineEdit, title: str) -> None:
        start = line_edit.text().strip() or str(self.dpa_path.parent)
        chosen = QFileDialog.getExistingDirectory(self, title, start, QFileDialog.ShowDirsOnly)
        if chosen:
            line_edit.setText(chosen)
            self.rescan()

    def rescan(self) -> None:
        sip = Path(self.sip_edit.text().strip()) if self.sip_edit.text().strip() else None
        plugins = Path(self.plugins_edit.text().strip()) if self.plugins_edit.text().strip() else None
        values = Path(self.values_edit.text().strip()) if self.values_edit.text().strip() else None
        result = discover_davinci_eb_inputs(
            self.dpa_path,
            sip_root=sip,
            eb_plugins_dir=plugins,
            eb_values_dir=values,
        )
        self._apply_discovery(result)

    def _apply_discovery(self, result: JointImportDiscovery) -> None:
        self.discovery = result
        if result.sip_root is not None:
            self.sip_edit.setText(str(result.sip_root))
        if result.selected_eb_plugins_dir is not None:
            self.plugins_edit.setText(str(result.selected_eb_plugins_dir))
        if result.selected_eb_values_dir is not None:
            self.values_edit.setText(str(result.selected_eb_values_dir))

        self.warning_label.setText("\n".join(result.warnings))
        self.warning_label.setVisible(bool(result.warnings))

        self.table.blockSignals(True)
        self.table.setRowCount(len(result.modules))
        for idx, row in enumerate(result.modules):
            chk_item = QTableWidgetItem()
            chk_item.setFlags(Qt.ItemIsUserCheckable | Qt.ItemIsEnabled | Qt.ItemIsSelectable)
            chk_item.setCheckState(Qt.Checked if row.default_selected else Qt.Unchecked)
            if not row.in_eb_plugins:
                chk_item.setFlags(Qt.ItemIsEnabled | Qt.ItemIsSelectable)
                chk_item.setCheckState(Qt.Unchecked)
            self.table.setItem(idx, 0, chk_item)

            self.table.setItem(idx, 1, QTableWidgetItem(row.module))
            self.table.setItem(idx, 2, QTableWidgetItem(row.action_label))

            if row.build_enabled is True:
                bld_text = "启用"
            elif row.build_enabled is False:
                bld_text = "排除"
            else:
                bld_text = "未知"
            self.table.setItem(idx, 3, QTableWidgetItem(bld_text))

            self.table.setItem(idx, 4, QTableWidgetItem("已有" if row.in_davinci else "-"))
            self.table.setItem(
                idx,
                5,
                QTableWidgetItem(", ".join(row.eb_value_files) if row.eb_value_files else ("无值文件" if row.in_eb_plugins else "-")),
            )
            self.table.setItem(idx, 6, QTableWidgetItem(self._definition_status(row)))
        self.table.blockSignals(False)
        self._update_table_actions()
        self._update_mixed_source_warning()

    def _update_table_actions(self) -> None:
        """Keep the action column aligned with the current import checkboxes."""
        if self.discovery is None:
            return
        self.table.blockSignals(True)
        try:
            for idx, row in enumerate(self.discovery.modules):
                checked = self.table.item(idx, 0) is not None and self.table.item(idx, 0).checkState() == Qt.Checked
                if checked and row.in_eb_values:
                    action = "替换 DaVinci" if row.in_davinci else "新增"
                elif row.in_davinci:
                    action = "保留 DaVinci"
                elif row.in_eb_plugins:
                    action = "不导入"
                else:
                    action = "无可用来源"
                self.table.item(idx, 2).setText(action)
        finally:
            self.table.blockSignals(False)

    @staticmethod
    def _definition_status(row) -> str:
        """Show explicit source status instead of an unexplained empty hint."""
        dv = (row.variant_hint or "").strip()
        if row.in_davinci and row.in_eb_values:
            return f"待校验（DaVinci: {dv}）" if dv else "待校验（两侧均有定义）"
        if row.in_davinci:
            return f"仅 DaVinci（{dv}）" if dv else "仅 DaVinci"
        if row.in_eb_values:
            return "仅 EB（未找到 DaVinci 定义）"
        if row.in_eb_plugins:
            return "仅 EB 插件定义，暂无值文件"
        return "无可用定义"

    def _update_mixed_source_warning(self) -> None:
        if self.discovery is None:
            self.mixed_warning_label.setVisible(False)
            return
        selected = self.selected_eb_modules() or set()
        if not selected:
            self.mixed_warning_label.setVisible(False)
            return
        left_on_davinci = [
            row.module
            for row in self.discovery.modules
            if row.in_davinci
            and row.in_eb_plugins
            and row.in_eb_values
            and (row.build_enabled is not False)
            and row.module not in selected
        ]
        if left_on_davinci:
            self.mixed_warning_label.setText(
                "⚠ 检测到 MCAL 混源风险：以下模块在 EB 中已有同源配置，但未勾选（将保留 DaVinci 旧源，可能导致时钟或 SwMinorVersion 不一致）："
                + ", ".join(left_on_davinci)
            )
            self.mixed_warning_label.setVisible(True)
        else:
            self.mixed_warning_label.setVisible(False)

    def _set_all_checked(self, checked: bool) -> None:
        state = Qt.Checked if checked else Qt.Unchecked
        for idx in range(self.table.rowCount()):
            item = self.table.item(idx, 0)
            if item is not None and (item.flags() & Qt.ItemIsUserCheckable):
                item.setCheckState(state)

    def eb_plugins_dir(self) -> Optional[Path]:
        txt = self.plugins_edit.text().strip()
        return Path(txt) if txt else None

    def eb_values_dir(self) -> Optional[Path]:
        txt = self.values_edit.text().strip()
        return Path(txt) if txt else None

    def selected_eb_modules(self) -> Optional[Set[str]]:
        selected: Set[str] = set()
        for idx in range(self.table.rowCount()):
            chk = self.table.item(idx, 0)
            name = self.table.item(idx, 1)
            if chk is not None and name is not None and chk.checkState() == Qt.Checked:
                selected.add(name.text())
        return selected

    def reuse_eb_libraries(self) -> bool:
        if self.reuse_eb_cb is None:
            return True
        return self.reuse_eb_cb.isChecked()

