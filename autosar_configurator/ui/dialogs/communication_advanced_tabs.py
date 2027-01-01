"""Tab 8 (CanNm), Tab 4 sub-tab (ComGwMapping), and CommSolvingDialog UI."""

from typing import Any, Dict, List, Optional

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QBrush, QColor, QFont
from PySide6.QtWidgets import (
    QAbstractItemView,
    QCheckBox,
    QComboBox,
    QDialog,
    QDoubleSpinBox,
    QGridLayout,
    QGroupBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPlainTextEdit,
    QPushButton,
    QSpinBox,
    QSplitter,
    QTabWidget,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from ...core.communication import (
    CANNM_PDU_POSITIONS,
    CanNmChannelRow,
    ComGwMappingRow,
    CommSolvingPlan,
    CommSolvingResult,
    CommunicationWorkbenchService,
)
from ...core.communication.cannm_gw import get_com_signal_gateway_status
from ...core.config_manager import PreLockedError
from .communication_p3b_tabs import CanNmPncWidget

_OK_COLOR = QColor("#1b7f37")
_WARN_COLOR = QColor("#a65e00")
_ERROR_COLOR = QColor("#b00020")
_MUTED_COLOR = QColor("#57606a")


def _ro_item(text: str, *, color: Optional[QColor] = None, bold: bool = False) -> QTableWidgetItem:
    item = QTableWidgetItem(text)
    item.setFlags(item.flags() & ~Qt.ItemIsEditable)
    if color is not None:
        item.setForeground(QBrush(color))
    if bold:
        f = QFont()
        f.setBold(True)
        item.setFont(f)
    return item


def _configure_table(table: QTableWidget) -> None:
    table.setSelectionBehavior(QAbstractItemView.SelectRows)
    table.setSelectionMode(QAbstractItemView.SingleSelection)
    table.setAlternatingRowColors(True)
    table.verticalHeader().setVisible(False)
    table.horizontalHeader().setStretchLastSection(True)


def _set_editable_combo(combo: QComboBox, value_or_leaf: str) -> None:
    if not value_or_leaf:
        if combo.isEditable():
            combo.setEditText("")
        return
    idx = combo.findData(value_or_leaf)
    if idx < 0:
        for i in range(combo.count()):
            data = str(combo.itemData(i) or "")
            if data.rstrip("/").rsplit("/", 1)[-1] == value_or_leaf:
                idx = i
                break
    if idx >= 0:
        combo.setCurrentIndex(idx)
    elif combo.isEditable():
        combo.setEditText(value_or_leaf)


# ----------------------------------------------------------------------
# Tab 8: CanNm Network Management
# ----------------------------------------------------------------------


class CanNmTab(QWidget):
    """View and edit CanNm global configuration and CanNmChannelConfig timers/PDUs."""

    config_changed = Signal()
    navigate_requested = Signal(str)

    def __init__(self, service: CommunicationWorkbenchService, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.service = service
        self._all_rows: List[CanNmChannelRow] = []
        self._visible_rows: List[CanNmChannelRow] = []

        outer_layout = QVBoxLayout(self)
        outer_layout.setContentsMargins(0, 0, 0, 0)
        self.sub_tabs = QTabWidget()
        channels_page = QWidget()
        layout = QVBoxLayout(channels_page)

        self.empty_label = QLabel("当前工程未加载 CanNm 模块。请先在模块树中添加或导入 CanNm 模块后进行配置。")
        self.empty_label.setStyleSheet("color: #a65e00; background: #fff3e0; padding: 6px 10px; border-radius: 4px;")
        self.empty_label.setWordWrap(True)
        layout.addWidget(self.empty_label)

        # Global config box
        self.global_box = QGroupBox("CanNm 全局配置 (CanNmGlobalConfig)")
        gl = QHBoxLayout(self.global_box)
        gl.addWidget(QLabel("主周期(ms):"))
        self.spin_main_period_ms = QDoubleSpinBox()
        self.spin_main_period_ms.setRange(1.0, 255.0)
        self.spin_main_period_ms.setDecimals(2)
        self.spin_main_period_ms.setSingleStep(1.0)
        self.spin_main_period_ms.setValue(10.0)
        gl.addWidget(self.spin_main_period_ms)

        self.chk_passive_mode = QCheckBox("PassiveMode")
        self.chk_bus_load_reduction = QCheckBox("BusLoadReduction")
        self.chk_com_user_data = QCheckBox("ComUserData")
        self.chk_pn_eira = QCheckBox("PnEiraCalc")
        gl.addWidget(self.chk_passive_mode)
        gl.addWidget(self.chk_bus_load_reduction)
        gl.addWidget(self.chk_com_user_data)
        gl.addWidget(self.chk_pn_eira)

        self.apply_global_btn = QPushButton("应用全局配置")
        self.apply_global_btn.clicked.connect(self._on_apply_global)
        gl.addWidget(self.apply_global_btn)
        gl.addStretch()
        layout.addWidget(self.global_box)

        # Toolbar
        top = QHBoxLayout()
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("搜索 CanNm 通道、ComMChannel 或 NM PDU...")
        self.search_edit.textChanged.connect(self._apply_filters)
        top.addWidget(self.search_edit, 1)

        self.delete_channel_btn = QPushButton("删除选中通道")
        self.delete_channel_btn.setEnabled(False)
        self.delete_channel_btn.clicked.connect(self._on_delete_channel)
        top.addWidget(self.delete_channel_btn)

        self.locate_btn = QPushButton("在基础编辑器中定位")
        self.locate_btn.setEnabled(False)
        self.locate_btn.clicked.connect(self._on_locate)
        top.addWidget(self.locate_btn)
        layout.addLayout(top)

        # Channel table
        self.table = QTableWidget(0, 10)
        self.table.setHorizontalHeaderLabels([
            "CanNm 通道",
            "ComMChannel",
            "NodeId",
            "NID / CBV",
            "MsgCycle(ms)",
            "Timeout(ms)",
            "MsgTimeout(ms)",
            "Repeat / Wait(ms)",
            "Rx / Tx PDU",
            "状态",
        ])
        _configure_table(self.table)
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        self.table.itemSelectionChanged.connect(self._on_selection_changed)
        layout.addWidget(self.table, 1)

        # Inline channel editor
        self.editor_box = QGroupBox("新建 / 编辑 CanNm 通道 (CanNmChannelConfig)")
        grid = QGridLayout(self.editor_box)

        grid.addWidget(QLabel("通道名:"), 0, 0)
        self.edit_channel_name = QLineEdit()
        self.edit_channel_name.setPlaceholderText("CanNmChannelConfig_0")
        grid.addWidget(self.edit_channel_name, 0, 1)

        grid.addWidget(QLabel("ComMChannel:"), 0, 2)
        self.combo_comm_channel = QComboBox()
        self.combo_comm_channel.setEditable(True)
        grid.addWidget(self.combo_comm_channel, 0, 3)

        grid.addWidget(QLabel("NodeId:"), 0, 4)
        self.spin_node_id = QSpinBox()
        self.spin_node_id.setRange(0, 255)
        grid.addWidget(self.spin_node_id, 0, 5)

        grid.addWidget(QLabel("NID 位置:"), 0, 6)
        self.combo_nid_pos = QComboBox()
        for p in CANNM_PDU_POSITIONS:
            self.combo_nid_pos.addItem(p, p)
        grid.addWidget(self.combo_nid_pos, 0, 7)

        grid.addWidget(QLabel("CBV 位置:"), 1, 0)
        self.combo_cbv_pos = QComboBox()
        for p in CANNM_PDU_POSITIONS:
            self.combo_cbv_pos.addItem(p, p)
        self.combo_cbv_pos.setCurrentIndex(1)
        grid.addWidget(self.combo_cbv_pos, 1, 1)

        grid.addWidget(QLabel("MsgCycle(ms):"), 1, 2)
        self.spin_msg_cycle_ms = QDoubleSpinBox()
        self.spin_msg_cycle_ms.setRange(0.0, 65535.0)
        self.spin_msg_cycle_ms.setDecimals(2)
        self.spin_msg_cycle_ms.setValue(100.0)
        grid.addWidget(self.spin_msg_cycle_ms, 1, 3)

        grid.addWidget(QLabel("Timeout(ms):"), 1, 4)
        self.spin_timeout_ms = QDoubleSpinBox()
        self.spin_timeout_ms.setRange(0.0, 65535.0)
        self.spin_timeout_ms.setDecimals(2)
        self.spin_timeout_ms.setValue(1000.0)
        grid.addWidget(self.spin_timeout_ms, 1, 5)

        grid.addWidget(QLabel("MsgTimeout(ms):"), 1, 6)
        self.spin_msg_timeout_ms = QDoubleSpinBox()
        self.spin_msg_timeout_ms.setRange(0.0, 65535.0)
        self.spin_msg_timeout_ms.setDecimals(2)
        self.spin_msg_timeout_ms.setValue(60.0)
        grid.addWidget(self.spin_msg_timeout_ms, 1, 7)

        grid.addWidget(QLabel("Repeat(ms):"), 2, 0)
        self.spin_repeat_ms = QDoubleSpinBox()
        self.spin_repeat_ms.setRange(0.0, 65535.0)
        self.spin_repeat_ms.setDecimals(2)
        self.spin_repeat_ms.setValue(400.0)
        grid.addWidget(self.spin_repeat_ms, 2, 1)

        grid.addWidget(QLabel("WaitBusSleep(ms):"), 2, 2)
        self.spin_wait_sleep_ms = QDoubleSpinBox()
        self.spin_wait_sleep_ms.setRange(0.0, 65535.0)
        self.spin_wait_sleep_ms.setDecimals(2)
        self.spin_wait_sleep_ms.setValue(750.0)
        grid.addWidget(self.spin_wait_sleep_ms, 2, 3)

        grid.addWidget(QLabel("Rx PDU:"), 2, 4)
        self.combo_rx_pdu = QComboBox()
        self.combo_rx_pdu.setEditable(True)
        grid.addWidget(self.combo_rx_pdu, 2, 5)

        grid.addWidget(QLabel("Tx PDU:"), 2, 6)
        self.combo_tx_pdu = QComboBox()
        self.combo_tx_pdu.setEditable(True)
        grid.addWidget(self.combo_tx_pdu, 2, 7)

        bottom_bar = QHBoxLayout()
        self.chk_active_wakeup = QCheckBox("ActiveWakeupBit")
        self.chk_pn_enabled = QCheckBox("PnEnabled")
        bottom_bar.addWidget(self.chk_active_wakeup)
        bottom_bar.addWidget(self.chk_pn_enabled)
        bottom_bar.addStretch()

        self.btn_add_channel = QPushButton("新建 CanNm 通道")
        self.btn_add_channel.clicked.connect(self._on_add_channel)
        bottom_bar.addWidget(self.btn_add_channel)

        self.btn_update_channel = QPushButton("更新选中通道")
        self.btn_update_channel.setEnabled(False)
        self.btn_update_channel.clicked.connect(self._on_update_channel)
        bottom_bar.addWidget(self.btn_update_channel)

        grid.addLayout(bottom_bar, 3, 0, 1, 8)
        layout.addWidget(self.editor_box)

        self.pnc_widget = CanNmPncWidget(service, self)
        self.pnc_widget.changed.connect(self.config_changed)
        self.pnc_widget.locate_requested.connect(self._on_pnc_locate)
        self.sub_tabs.addTab(channels_page, "CanNm 通道与时序")
        self.sub_tabs.addTab(self.pnc_widget, "PNC 局部网络位图")
        outer_layout.addWidget(self.sub_tabs)

        self.reload()

    def reload(self) -> None:
        has_cannm = self.service._cfg("CanNm") is not None
        self.empty_label.setVisible(not has_cannm)
        self.global_box.setEnabled(has_cannm)
        self.editor_box.setEnabled(has_cannm)

        # Populate ComMChannel & EcuC PDU combos
        self.combo_comm_channel.clear()
        self.combo_comm_channel.addItem("", "")
        for name, ref_path in self.service.list_comm_channel_options():
            self.combo_comm_channel.addItem(name, ref_path)

        self.combo_rx_pdu.clear()
        self.combo_tx_pdu.clear()
        self.combo_rx_pdu.addItem("", "")
        self.combo_tx_pdu.addItem("", "")
        for name, ref_path in self.service.list_ecuc_pdu_options():
            self.combo_rx_pdu.addItem(name, ref_path)
            self.combo_tx_pdu.addItem(name, ref_path)

        ginfo = self.service.get_cannm_global_config()
        if ginfo is not None:
            if ginfo.main_function_period_sec is not None and ginfo.main_function_period_sec > 0:
                self.spin_main_period_ms.setValue(round(ginfo.main_function_period_sec * 1000.0, 2))
            self.chk_passive_mode.setChecked(ginfo.passive_mode_enabled)
            self.chk_bus_load_reduction.setChecked(ginfo.bus_load_reduction_enabled)
            self.chk_com_user_data.setChecked(ginfo.com_user_data_support)
            self.chk_pn_eira.setChecked(ginfo.pn_eira_calc_enabled)

        self._all_rows = self.service.list_cannm_channel_rows() if has_cannm else []
        self._apply_filters()
        if hasattr(self, "pnc_widget"):
            self.pnc_widget.reload()

    def _apply_filters(self) -> None:
        q = self.search_edit.text().strip().lower()
        self._visible_rows = []
        for r in self._all_rows:
            if q:
                hay = (
                    f"{r.channel_name} {r.comm_channel_name} "
                    f"{' '.join(r.rx_pdu_names)} {r.tx_pdu_name}"
                ).lower()
                if q not in hay:
                    continue
            self._visible_rows.append(r)

        self.table.setRowCount(len(self._visible_rows))
        for idx, r in enumerate(self._visible_rows):
            nid_short = r.nid_position.replace("CANNM_PDU_", "")
            cbv_short = r.cbv_position.replace("CANNM_PDU_", "")
            comm_txt = r.comm_channel_name or "-"
            if r.comm_nm_variant:
                comm_txt = f"{comm_txt} ({r.comm_nm_variant})"
            rx_txt = ", ".join(r.rx_pdu_names) if r.rx_pdu_names else "-"
            tx_txt = r.tx_pdu_name or "-"
            status_txt = "⚠️ 异常" if r.has_issue else "✅ 正常"
            items = [
                _ro_item(r.channel_name, bold=True),
                _ro_item(comm_txt),
                _ro_item("-" if r.node_id is None else f"0x{r.node_id:02X}"),
                _ro_item(f"{nid_short} / {cbv_short}"),
                _ro_item("-" if r.msg_cycle_time_ms is None else f"{r.msg_cycle_time_ms:g}"),
                _ro_item("-" if r.timeout_time_ms is None else f"{r.timeout_time_ms:g}"),
                _ro_item("-" if r.msg_timeout_time_ms is None else f"{r.msg_timeout_time_ms:g}"),
                _ro_item(
                    f"{'-' if r.repeat_message_time_ms is None else f'{r.repeat_message_time_ms:g}'} / "
                    f"{'-' if r.wait_bus_sleep_time_ms is None else f'{r.wait_bus_sleep_time_ms:g}'}"
                ),
                _ro_item(f"RX:{rx_txt} | TX:{tx_txt}"),
                _ro_item(status_txt, color=_WARN_COLOR if r.has_issue else _OK_COLOR),
            ]
            for c_idx, it in enumerate(items):
                self.table.setItem(idx, c_idx, it)
        self._on_selection_changed()

    def _current_row(self) -> Optional[CanNmChannelRow]:
        sel = self.table.selectionModel().selectedRows()
        if not sel:
            return None
        idx = sel[0].row()
        if 0 <= idx < len(self._visible_rows):
            return self._visible_rows[idx]
        return None

    def _on_selection_changed(self) -> None:
        row = self._current_row()
        has_row = row is not None
        self.delete_channel_btn.setEnabled(has_row)
        self.btn_update_channel.setEnabled(has_row)
        self.locate_btn.setEnabled(has_row and bool(row.container_path))
        if row is None:
            return
        self.edit_channel_name.setText(row.channel_name)
        _set_editable_combo(self.combo_comm_channel, row.comm_channel_ref or row.comm_channel_name)
        if row.node_id is not None:
            self.spin_node_id.setValue(row.node_id)
        idx_nid = self.combo_nid_pos.findData(row.nid_position)
        if idx_nid >= 0:
            self.combo_nid_pos.setCurrentIndex(idx_nid)
        idx_cbv = self.combo_cbv_pos.findData(row.cbv_position)
        if idx_cbv >= 0:
            self.combo_cbv_pos.setCurrentIndex(idx_cbv)
        if row.msg_cycle_time_ms is not None:
            self.spin_msg_cycle_ms.setValue(row.msg_cycle_time_ms)
        if row.timeout_time_ms is not None:
            self.spin_timeout_ms.setValue(row.timeout_time_ms)
        if row.msg_timeout_time_ms is not None:
            self.spin_msg_timeout_ms.setValue(row.msg_timeout_time_ms)
        if row.repeat_message_time_ms is not None:
            self.spin_repeat_ms.setValue(row.repeat_message_time_ms)
        if row.wait_bus_sleep_time_ms is not None:
            self.spin_wait_sleep_ms.setValue(row.wait_bus_sleep_time_ms)
        _set_editable_combo(self.combo_rx_pdu, row.rx_pdu_refs[0] if row.rx_pdu_refs else "")
        _set_editable_combo(self.combo_tx_pdu, row.tx_pdu_ref or "")
        self.chk_active_wakeup.setChecked(row.active_wakeup_bit_enabled)
        self.chk_pn_enabled.setChecked(row.pn_enabled)

    @staticmethod
    def _combo_value(combo: QComboBox) -> str:
        text = combo.currentText().strip()
        if not text:
            return ""
        idx = combo.currentIndex()
        if idx >= 0 and combo.itemText(idx).strip() == text:
            data = str(combo.itemData(idx) or "").strip()
            if data:
                return data
        return text

    def _on_apply_global(self) -> None:
        try:
            self.service.update_cannm_global_config(
                main_function_period_ms=self.spin_main_period_ms.value(),
                passive_mode_enabled=self.chk_passive_mode.isChecked(),
                bus_load_reduction_enabled=self.chk_bus_load_reduction.isChecked(),
                com_user_data_support=self.chk_com_user_data.isChecked(),
                pn_eira_calc_enabled=self.chk_pn_eira.isChecked(),
            )
        except (PreLockedError, ValueError) as exc:
            QMessageBox.warning(self, "应用 CanNm 全局配置失败", str(exc))
            return
        self.reload()
        self.config_changed.emit()

    def _on_add_channel(self) -> None:
        ch_name = self.edit_channel_name.text().strip()
        if not ch_name:
            QMessageBox.warning(self, "参数缺失", "请填写 CanNm 通道短名称。")
            return
        try:
            self.service.add_cannm_channel(
                channel_name=ch_name,
                comm_channel_ref=self._combo_value(self.combo_comm_channel),
                node_id=self.spin_node_id.value(),
                nid_position=self.combo_nid_pos.currentData(),
                cbv_position=self.combo_cbv_pos.currentData(),
                timeout_time_ms=self.spin_timeout_ms.value(),
                msg_cycle_time_ms=self.spin_msg_cycle_ms.value(),
                msg_timeout_time_ms=self.spin_msg_timeout_ms.value(),
                repeat_message_time_ms=self.spin_repeat_ms.value(),
                wait_bus_sleep_time_ms=self.spin_wait_sleep_ms.value(),
                active_wakeup_bit_enabled=self.chk_active_wakeup.isChecked(),
                pn_enabled=self.chk_pn_enabled.isChecked(),
                rx_pdu_ref=self._combo_value(self.combo_rx_pdu),
                tx_pdu_ref=self._combo_value(self.combo_tx_pdu),
            )
        except (PreLockedError, ValueError) as exc:
            QMessageBox.warning(self, "新建 CanNm 通道失败", str(exc))
            return
        self.reload()
        self.config_changed.emit()

    def _on_update_channel(self) -> None:
        row = self._current_row()
        if row is None:
            return
        target = row.channel_name
        try:
            self.service.update_cannm_channel(
                target,
                comm_channel_ref=self._combo_value(self.combo_comm_channel),
                node_id=self.spin_node_id.value(),
                nid_position=self.combo_nid_pos.currentData(),
                cbv_position=self.combo_cbv_pos.currentData(),
                timeout_time_ms=self.spin_timeout_ms.value(),
                msg_cycle_time_ms=self.spin_msg_cycle_ms.value(),
                msg_timeout_time_ms=self.spin_msg_timeout_ms.value(),
                repeat_message_time_ms=self.spin_repeat_ms.value(),
                wait_bus_sleep_time_ms=self.spin_wait_sleep_ms.value(),
                active_wakeup_bit_enabled=self.chk_active_wakeup.isChecked(),
                pn_enabled=self.chk_pn_enabled.isChecked(),
                rx_pdu_ref=self._combo_value(self.combo_rx_pdu),
                tx_pdu_ref=self._combo_value(self.combo_tx_pdu),
            )
        except (PreLockedError, ValueError) as exc:
            QMessageBox.warning(self, "更新 CanNm 通道失败", str(exc))
            return
        self.reload()
        for r_idx, r in enumerate(self._visible_rows):
            if r.channel_name == target:
                self.table.selectRow(r_idx)
                break
        self.config_changed.emit()

    def _on_delete_channel(self) -> None:
        row = self._current_row()
        if row is None:
            return
        try:
            ok = self.service.delete_cannm_channel(row.channel_name)
        except PreLockedError as exc:
            QMessageBox.warning(self, "删除受限", str(exc))
            return
        if ok:
            self.reload()
            self.config_changed.emit()

    def _on_locate(self) -> None:
        row = self._current_row()
        if row is not None and row.container_path:
            self.navigate_requested.emit(row.container_path)

    def _on_pnc_locate(self, _module_name: str, container_path: str) -> None:
        if container_path:
            self.navigate_requested.emit(container_path)

    def show_channels_subtab(self) -> None:
        self.sub_tabs.setCurrentIndex(0)

    def show_pnc_subtab(self) -> None:
        self.sub_tabs.setCurrentIndex(1)

    def focus_container(self, container_path: str) -> None:
        if not container_path:
            return
        if "ComMPnc" in container_path or "CanNmPnInfo" in container_path or "/ComM/" in container_path:
            self.show_pnc_subtab()
            self.pnc_widget.focus_container(container_path)
            return
        self.show_channels_subtab()
        for r_idx, r in enumerate(self._visible_rows):
            if r.container_path and (container_path == r.container_path or container_path.startswith(r.container_path + "/")):
                self.table.selectRow(r_idx)
                return


# ----------------------------------------------------------------------
# Tab 4 Sub-Tab: Com Signal Gateway (ComGwMapping)
# ----------------------------------------------------------------------


class ComGwMappingWidget(QWidget):
    """View, add, fan-out (1-to-N), update, and delete ``Com/ComConfig/ComGwMapping`` entries."""

    config_changed = Signal()
    navigate_requested = Signal(str)

    def __init__(self, service: CommunicationWorkbenchService, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.service = service
        self._all_rows: List[ComGwMappingRow] = []
        self._visible_rows: List[ComGwMappingRow] = []

        layout = QVBoxLayout(self)

        hint_row = QHBoxLayout()
        hint = QLabel(
            "Com 信号级网关 (ComGwMapping)：将 RX ComSignal / ComGroupSignal 信号映射转发至 1..N 个 TX 目标信号。"
        )
        hint.setStyleSheet("color: #57606a;")
        hint.setWordWrap(True)
        hint_row.addWidget(hint, 1)

        self.gw_status_label = QLabel("")
        hint_row.addWidget(self.gw_status_label)
        layout.addLayout(hint_row)

        top = QHBoxLayout()
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("搜索映射名、源信号或目的信号...")
        self.search_edit.textChanged.connect(self._apply_filters)
        top.addWidget(self.search_edit, 1)

        self.remove_dest_btn = QPushButton("删除选中目的分支")
        self.remove_dest_btn.setEnabled(False)
        self.remove_dest_btn.clicked.connect(self._on_remove_dest)
        top.addWidget(self.remove_dest_btn)

        self.delete_btn = QPushButton("删除选中映射")
        self.delete_btn.setEnabled(False)
        self.delete_btn.clicked.connect(self._on_delete_mapping)
        top.addWidget(self.delete_btn)

        self.locate_btn = QPushButton("在基础编辑器中定位")
        self.locate_btn.setEnabled(False)
        self.locate_btn.clicked.connect(self._on_locate)
        top.addWidget(self.locate_btn)
        layout.addLayout(top)

        self.table = QTableWidget(0, 8)
        self.table.setHorizontalHeaderLabels([
            "映射名 (ComGwMapping)",
            "源信号 / 描述",
            "源 IPdu (方向)",
            "源位宽",
            "目的信号 / 描述",
            "目的 IPdu (方向)",
            "目的位宽",
            "状态",
        ])
        _configure_table(self.table)
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        self.table.itemSelectionChanged.connect(self._on_selection_changed)
        layout.addWidget(self.table, 1)

        box = QGroupBox("新建 / 调整 Com 信号网关映射")
        grid = QGridLayout(box)

        grid.addWidget(QLabel("映射名:"), 0, 0)
        self.edit_mapping_name = QLineEdit()
        self.edit_mapping_name.setPlaceholderText("GwSig_VehicleSpeed")
        grid.addWidget(self.edit_mapping_name, 0, 1)

        grid.addWidget(QLabel("源信号 (RX):"), 0, 2)
        self.combo_src_signal = QComboBox()
        self.combo_src_signal.setEditable(True)
        grid.addWidget(self.combo_src_signal, 0, 3)

        grid.addWidget(QLabel("目的信号 (TX):"), 0, 4)
        self.combo_dest_signal = QComboBox()
        self.combo_dest_signal.setEditable(True)
        grid.addWidget(self.combo_dest_signal, 0, 5)

        btn_row = QHBoxLayout()
        self.btn_add_mapping = QPushButton("添加信号网关")
        self.btn_add_mapping.clicked.connect(self._on_add_mapping)
        btn_row.addWidget(self.btn_add_mapping)

        self.btn_add_dest = QPushButton("追加目的信号 (1对多)")
        self.btn_add_dest.setEnabled(False)
        self.btn_add_dest.clicked.connect(self._on_add_dest)
        btn_row.addWidget(self.btn_add_dest)

        self.btn_update_mapping = QPushButton("更新选中分支")
        self.btn_update_mapping.setEnabled(False)
        self.btn_update_mapping.clicked.connect(self._on_update_mapping)
        btn_row.addWidget(self.btn_update_mapping)
        btn_row.addStretch()
        grid.addLayout(btn_row, 1, 0, 1, 6)

        grid.setColumnStretch(1, 1)
        grid.setColumnStretch(3, 1)
        grid.setColumnStretch(5, 1)
        layout.addWidget(box)

        self.reload()

    def reload(self) -> None:
        has_com = self.service._cfg("Com") is not None
        self.btn_add_mapping.setEnabled(has_com)
        if has_com:
            enabled, raw = get_com_signal_gateway_status(self.service)
            if enabled:
                self.gw_status_label.setText(f"ComSignalGateway: {raw}")
                self.gw_status_label.setStyleSheet("color: #1b7f37; font-size: 12px;")
            else:
                self.gw_status_label.setText(f"⚠️ ComSignalGateway={raw}")
                self.gw_status_label.setStyleSheet("color: #a65e00; font-weight: bold; font-size: 12px;")
        else:
            self.gw_status_label.setText("未加载 Com 模块")
            self.gw_status_label.setStyleSheet("color: #57606a; font-size: 12px;")

        self.combo_src_signal.clear()
        self.combo_src_signal.addItem("", "")
        for lbl, ref_path in self.service.list_com_signal_options("RX"):
            self.combo_src_signal.addItem(lbl, ref_path)
        for lbl, ref_path in self.service.list_com_signal_options("TX"):
            self.combo_src_signal.addItem(lbl, ref_path)

        self.combo_dest_signal.clear()
        self.combo_dest_signal.addItem("", "")
        for lbl, ref_path in self.service.list_com_signal_options("TX"):
            self.combo_dest_signal.addItem(lbl, ref_path)
        for lbl, ref_path in self.service.list_com_signal_options("RX"):
            self.combo_dest_signal.addItem(lbl, ref_path)

        self._all_rows = self.service.list_com_gw_rows() if has_com else []
        self._apply_filters()

    def _apply_filters(self) -> None:
        q = self.search_edit.text().strip().lower()
        self._visible_rows = []
        for r in self._all_rows:
            if q:
                hay = (
                    f"{r.mapping_name} {r.source_signal_name} {r.source_ipdu_name} "
                    f"{r.dest_signal_name} {r.dest_ipdu_name}"
                ).lower()
                if q not in hay:
                    continue
            self._visible_rows.append(r)

        self.table.setRowCount(len(self._visible_rows))
        for idx, r in enumerate(self._visible_rows):
            map_txt = f"{r.mapping_name} [{r.dest_index}/{r.dest_count}]" if r.dest_count > 1 else r.mapping_name
            src_txt = r.source_signal_name or ("<描述>" if r.source_kind == "DESCRIPTION" else "-")
            dest_txt = r.dest_signal_name or ("<描述>" if r.dest_kind == "DESCRIPTION" else "-")
            src_ipdu_txt = f"{r.source_ipdu_name or '-'} ({r.source_direction or '?'})"
            dest_ipdu_txt = f"{r.dest_ipdu_name or '-'} ({r.dest_direction or '?'})"
            if r.has_broken_src or r.has_broken_dest:
                st_txt, st_col = "❌ 断链", _ERROR_COLOR
            elif r.has_direction_error:
                st_txt, st_col = "❌ 方向错误", _ERROR_COLOR
            elif r.has_size_mismatch:
                st_txt, st_col = "⚠️ 位宽差异", _WARN_COLOR
            elif r.has_dest_conflict:
                st_txt, st_col = "⚠️ 目的冲突", _WARN_COLOR
            else:
                st_txt, st_col = "✅ 正常", _OK_COLOR

            items = [
                _ro_item(map_txt, bold=True),
                _ro_item(src_txt),
                _ro_item(src_ipdu_txt),
                _ro_item("-" if r.source_bit_size is None else f"{r.source_bit_size} bit"),
                _ro_item(dest_txt),
                _ro_item(dest_ipdu_txt),
                _ro_item("-" if r.dest_bit_size is None else f"{r.dest_bit_size} bit"),
                _ro_item(st_txt, color=st_col),
            ]
            for c_idx, it in enumerate(items):
                self.table.setItem(idx, c_idx, it)
        self._on_selection_changed()

    def _current_row(self) -> Optional[ComGwMappingRow]:
        sel = self.table.selectionModel().selectedRows()
        if not sel:
            return None
        idx = sel[0].row()
        if 0 <= idx < len(self._visible_rows):
            return self._visible_rows[idx]
        return None

    def _on_selection_changed(self) -> None:
        row = self._current_row()
        has_row = row is not None
        self.delete_btn.setEnabled(has_row)
        self.remove_dest_btn.setEnabled(has_row and row.dest_count > 1 and bool(row.dest_container_name))
        self.btn_add_dest.setEnabled(has_row)
        self.btn_update_mapping.setEnabled(has_row)
        self.locate_btn.setEnabled(has_row and bool(row.dest_container_path or row.container_path))
        if row is None:
            return
        self.edit_mapping_name.setText(row.mapping_name)
        _set_editable_combo(self.combo_src_signal, row.source_signal_ref or row.source_signal_name)
        _set_editable_combo(self.combo_dest_signal, row.dest_signal_ref or row.dest_signal_name)

    @staticmethod
    def _combo_signal_ref(combo: QComboBox) -> str:
        text = combo.currentText().strip()
        if not text:
            return ""
        idx = combo.currentIndex()
        if idx >= 0 and combo.itemText(idx).strip() == text:
            data = str(combo.itemData(idx) or "").strip()
            if data:
                return data
        return text.split("(", 1)[0].strip()

    def _on_add_mapping(self) -> None:
        name = self.edit_mapping_name.text().strip()
        src_ref = self._combo_signal_ref(self.combo_src_signal)
        dest_ref = self._combo_signal_ref(self.combo_dest_signal)
        if not name or not src_ref or not dest_ref:
            QMessageBox.warning(self, "参数缺失", "请填写映射名、源信号与目的信号。")
            return
        try:
            self.service.add_com_gw_mapping(
                mapping_name=name,
                source_signal_ref=src_ref,
                dest_signal_refs=[dest_ref],
            )
        except (PreLockedError, ValueError) as exc:
            QMessageBox.warning(self, "添加信号网关失败", str(exc))
            return
        self.reload()
        self.config_changed.emit()

    def _on_add_dest(self) -> None:
        row = self._current_row()
        if row is None:
            return
        dest_ref = self._combo_signal_ref(self.combo_dest_signal)
        if not dest_ref:
            QMessageBox.warning(self, "参数缺失", "请选择或输入要追加的目的信号。")
            return
        target = row.mapping_name
        try:
            new_dest = self.service.add_com_gw_destination(target, dest_ref)
        except (PreLockedError, ValueError) as exc:
            QMessageBox.warning(self, "追加目的分支失败", str(exc))
            return
        self.reload()
        for r_idx, r in enumerate(self._visible_rows):
            if r.mapping_name == target and r.dest_container_name == new_dest.short_name:
                self.table.selectRow(r_idx)
                break
        self.config_changed.emit()

    def _on_update_mapping(self) -> None:
        row = self._current_row()
        if row is None:
            return
        src_ref = self._combo_signal_ref(self.combo_src_signal)
        dest_ref = self._combo_signal_ref(self.combo_dest_signal)
        if not src_ref or not dest_ref:
            QMessageBox.warning(self, "参数缺失", "源信号和目的信号不能为空。")
            return
        target = row.mapping_name
        dest_name = row.dest_container_name or None
        try:
            self.service.update_com_gw_mapping(
                target,
                source_signal_ref=src_ref,
                dest_container_name=dest_name,
                dest_signal_ref=dest_ref,
            )
        except (PreLockedError, ValueError) as exc:
            QMessageBox.warning(self, "更新信号网关失败", str(exc))
            return
        self.reload()
        for r_idx, r in enumerate(self._visible_rows):
            if r.mapping_name == target and (not dest_name or r.dest_container_name == dest_name):
                self.table.selectRow(r_idx)
                break
        self.config_changed.emit()

    def _on_remove_dest(self) -> None:
        row = self._current_row()
        if row is None or not row.dest_container_name:
            return
        try:
            ok = self.service.remove_com_gw_destination(row.mapping_name, row.dest_container_name)
        except (PreLockedError, ValueError) as exc:
            QMessageBox.warning(self, "删除目的分支失败", str(exc))
            return
        if ok:
            self.reload()
            self.config_changed.emit()

    def _on_delete_mapping(self) -> None:
        row = self._current_row()
        if row is None:
            return
        try:
            ok = self.service.delete_com_gw_mapping(row.mapping_name)
        except PreLockedError as exc:
            QMessageBox.warning(self, "删除受限", str(exc))
            return
        if ok:
            self.reload()
            self.config_changed.emit()

    def _on_locate(self) -> None:
        row = self._current_row()
        if row is None:
            return
        target = row.dest_container_path if (row.dest_count > 1 and row.dest_container_path) else row.container_path
        if target:
            self.navigate_requested.emit(target)


# ----------------------------------------------------------------------
# Health-Banner One-Click Solving Dialog
# ----------------------------------------------------------------------


class CommSolvingDialog(QDialog):
    """Preview and selectively apply automatic Solving Actions across communication modules."""

    def __init__(self, service: CommunicationWorkbenchService, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.service = service
        self.plan: CommSolvingPlan = service.plan_comm_solving()
        self.result: Optional[CommSolvingResult] = None
        self._diag_by_pair: Dict[tuple, Any] = {}
        self._diag_by_code: Dict[str, Any] = {}
        try:
            for d in service.collect_diagnostics():
                self._diag_by_pair.setdefault((d.code, d.container_path), d)
                self._diag_by_code.setdefault(d.code, d)
        except Exception:
            pass

        self.setWindowTitle("通信配置一键修复 (Solving Actions)")
        self.resize(960, 600)

        layout = QVBoxLayout(self)

        self.summary_label = QLabel("")
        self.summary_label.setWordWrap(True)
        layout.addWidget(self.summary_label)

        splitter = QSplitter(Qt.Vertical)

        self.table = QTableWidget(0, 5)
        self.table.setHorizontalHeaderLabels([
            "启用",
            "规则 / 级别",
            "目标模块 / 容器",
            "修复项",
            "变更预览",
        ])
        _configure_table(self.table)
        self.table.horizontalHeader().setSectionResizeMode(3, QHeaderView.Stretch)
        self.table.horizontalHeader().setSectionResizeMode(4, QHeaderView.Stretch)
        self.table.itemChanged.connect(self._on_table_item_changed)
        self.table.currentCellChanged.connect(self._on_current_row_changed)
        splitter.addWidget(self.table)

        detail_container = QWidget()
        detail_layout = QVBoxLayout(detail_container)
        detail_layout.setContentsMargins(0, 4, 0, 0)
        detail_header_row = QHBoxLayout()
        self.detail_header = QLabel("选中项详细说明（问题发生原因与修复方案）：")
        detail_header_row.addWidget(self.detail_header)
        detail_header_row.addStretch()
        self.toggle_all_details_btn = QPushButton("查看全部已勾选明细")
        self.toggle_all_details_btn.setCheckable(True)
        self.toggle_all_details_btn.toggled.connect(self._on_toggle_all_details)
        detail_header_row.addWidget(self.toggle_all_details_btn)
        detail_layout.addLayout(detail_header_row)

        self.detail_view = QPlainTextEdit()
        self.detail_view.setReadOnly(True)
        detail_layout.addWidget(self.detail_view, 1)
        splitter.addWidget(detail_container)
        splitter.setSizes([320, 220])
        layout.addWidget(splitter, 1)

        btn_row = QHBoxLayout()
        self.select_all_btn = QPushButton("全选")
        self.select_all_btn.clicked.connect(lambda: self._set_all_checked(True))
        btn_row.addWidget(self.select_all_btn)

        self.deselect_all_btn = QPushButton("全不选")
        self.deselect_all_btn.clicked.connect(lambda: self._set_all_checked(False))
        btn_row.addWidget(self.deselect_all_btn)
        btn_row.addStretch()

        self.apply_btn = QPushButton("应用勾选修复")
        self.apply_btn.clicked.connect(self._on_apply)
        btn_row.addWidget(self.apply_btn)

        self.cancel_btn = QPushButton("取消")
        self.cancel_btn.clicked.connect(self.reject)
        btn_row.addWidget(self.cancel_btn)
        layout.addLayout(btn_row)

        self._showing_all_details = False
        self._populate()

    def _format_action_detail(self, act: Any, index: Optional[int] = None) -> str:
        diag = self._diag_by_pair.get((act.code, act.container_path)) or self._diag_by_code.get(act.code)
        cause = (getattr(diag, "message", None) or "").strip() or f"检测到规则 {act.code} 对应的通信配置异常。"
        suggested = (getattr(diag, "suggested_fix", None) or "").strip()
        prefix = f"#{index} " if index is not None else ""
        lines = [
            f"{prefix}{act.title}  [{act.severity.upper()} | {act.code}]",
            f"目标模块：{act.module_name}",
            f"定位路径：{act.container_path}",
            "",
            "【问题发生原因】",
            cause,
            "",
            "【修复方案与具体变更】",
            act.description or act.title,
        ]
        if suggested and suggested not in (act.description or ""):
            lines.append(f"补充建议：{suggested}")
        lines.extend([
            "",
            "【风险与注意事项】",
            "修复仅写入当前工作台内存，点「确定」提交到撤销栈（Ctrl+Z 可回退），点「取消」或「恢复」可回滚；受 Pre-Compile 锁保护的参数将被跳过。",
        ])
        return "\n".join(lines)

    def _populate(self) -> None:
        acts = self.plan.actions
        unfix = self.plan.unfixable_count
        self.summary_label.setText(
            f"检测到 {len(acts)} 项可自动修复配置问题（另有 {unfix} 项结构/断链或位域问题需手动调整）。"
            "请核对每条问题原因与变更方案后再勾选应用；修复仅写入当前工作台内存，点「确定」提交到撤销栈，点「取消」或「恢复」可回滚。"
        )
        self.table.blockSignals(True)
        try:
            self.table.setRowCount(len(acts))
            for idx, act in enumerate(acts):
                chk_item = QTableWidgetItem("")
                chk_item.setFlags(Qt.ItemIsEnabled | Qt.ItemIsSelectable | Qt.ItemIsUserCheckable)
                chk_item.setCheckState(Qt.Checked)
                chk_item.setData(Qt.UserRole, act.action_id)
                self.table.setItem(idx, 0, chk_item)

                sev_col = _ERROR_COLOR if act.severity == "error" else _WARN_COLOR
                self.table.setItem(idx, 1, _ro_item(f"{act.code} ({act.severity})", color=sev_col, bold=True))
                self.table.setItem(idx, 2, _ro_item(f"[{act.module_name}] {act.container_path}"))
                self.table.setItem(idx, 3, _ro_item(act.title))
                desc_item = _ro_item(act.description, color=_MUTED_COLOR)
                desc_item.setToolTip(self._format_action_detail(act, index=idx + 1))
                self.table.setItem(idx, 4, desc_item)
        finally:
            self.table.blockSignals(False)
        self._refresh_apply_state()
        if acts:
            self.table.selectRow(0)
            self._show_row_detail(0)
        else:
            self.detail_view.setPlainText("当前没有可自动修复的通信栈问题。")

    def _refresh_apply_state(self) -> None:
        count = len(self._selected_action_ids())
        self.apply_btn.setEnabled(bool(self.plan.actions))
        self.apply_btn.setText(f"应用勾选修复 ({count})" if self.plan.actions else "应用勾选修复")

    def _on_table_item_changed(self, item: QTableWidgetItem) -> None:
        if item.column() != 0:
            return
        self._refresh_apply_state()
        if self._showing_all_details:
            self._show_all_selected_details()

    def _on_current_row_changed(self, current_row: int, _cur_col: int, _prev_row: int, _prev_col: int) -> None:
        if not self._showing_all_details:
            self._show_row_detail(current_row)

    def _on_toggle_all_details(self, checked: bool) -> None:
        self._showing_all_details = bool(checked)
        if self._showing_all_details:
            self.detail_header.setText("全部已勾选修复项完整说明：")
            self._show_all_selected_details()
        else:
            self.detail_header.setText("选中项详细说明（问题发生原因与修复方案）：")
            row = self.table.currentRow()
            self._show_row_detail(row if row >= 0 else 0)

    def _show_row_detail(self, row: int) -> None:
        if 0 <= row < len(self.plan.actions):
            self.detail_view.setPlainText(self._format_action_detail(self.plan.actions[row], index=row + 1))
        else:
            self.detail_view.setPlainText("")

    def _show_all_selected_details(self) -> None:
        selected_ids = set(self._selected_action_ids())
        chosen = [a for a in self.plan.actions if a.action_id in selected_ids]
        if not chosen:
            self.detail_view.setPlainText("当前未勾选任何修复项。")
            return
        blocks = [self._format_action_detail(act, index=i + 1) for i, act in enumerate(chosen)]
        self.detail_view.setPlainText(("\n\n" + ("─" * 60) + "\n\n").join(blocks))

    def _set_all_checked(self, checked: bool) -> None:
        state = Qt.Checked if checked else Qt.Unchecked
        self.table.blockSignals(True)
        try:
            for idx in range(self.table.rowCount()):
                it = self.table.item(idx, 0)
                if it is not None:
                    it.setCheckState(state)
        finally:
            self.table.blockSignals(False)
        self._refresh_apply_state()
        if self._showing_all_details:
            self._show_all_selected_details()

    def _selected_action_ids(self) -> List[str]:
        ids: List[str] = []
        for idx in range(self.table.rowCount()):
            it = self.table.item(idx, 0)
            if it is not None and it.checkState() == Qt.Checked:
                aid = it.data(Qt.UserRole)
                if aid:
                    ids.append(str(aid))
        return ids

    def _on_apply(self) -> None:
        ids = self._selected_action_ids()
        if not ids:
            QMessageBox.information(self, "未选择修复项", "请至少勾选一项自动修复操作。")
            return
        res = self.service.apply_comm_solving(self.plan, selected_action_ids=ids)
        self.result = res
        if res.skipped_locked or res.failed:
            lines: List[str] = []
            if res.skipped_locked:
                lines.append("以下项因 Pre-Compile 锁定被跳过：\n" + "\n".join(res.skipped_locked[:5]))
            if res.failed:
                lines.append("以下项执行失败：\n" + "\n".join(res.failed[:5]))
            QMessageBox.warning(self, "部分修复受限", "\n\n".join(lines))
        self.accept()
