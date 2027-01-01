"""Five tab widgets for the Communication Configuration Workbench."""

from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QBrush, QColor, QFont
from PySide6.QtWidgets import (
    QAbstractItemView,
    QCheckBox,
    QComboBox,
    QDoubleSpinBox,
    QFileDialog,
    QGridLayout,
    QGroupBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QRadioButton,
    QSpinBox,
    QSplitter,
    QTabWidget,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from .communication_advanced_tabs import ComGwMappingWidget
from .communication_update_tab import CommUpdateWorkflowWidget

from ...core.communication import (
    CAN_ID_TYPES,
    COM_ENDIANNESS,
    COM_SIGNAL_TYPES,
    COM_TRANSFER_PROPS,
    COM_TX_MODES,
    CanMailboxSyncItem,
    CanMailboxSyncPlan,
    CommChannelRow,
    CommMessageRow,
    CommSignalRow,
    CommunicationWorkbenchService,
    DbcSyncPlan,
    ExtractSyncPlan,
    PduRRoutingRow,
    apply_can_mailbox_sync,
    apply_dbc_sync,
    apply_extract_sync,
    plan_can_mailbox_sync,
    plan_dbc_sync,
    plan_extract_sync,
)
from ...core.communication.service import _iter_containers_by_def
from ...core.communication.solving import collect_can_filter_coverage_diagnostics
from ...core.config_manager import PreLockedError
from ...core.importers.dbc_importer import DbcParser

_OK_COLOR = QColor("#1b7f37")
_WARN_COLOR = QColor("#a65e00")
_ERROR_COLOR = QColor("#b00020")
_MUTED_COLOR = QColor("#57606a")
_OVERLAP_BG = QColor("#ffcdd2")
_OOB_BG = QColor("#ffe0b2")
_EMPTY_BG = QColor("#fafafa")

_SIG_PALETTE = (
    QColor("#e3f2fd"),
    QColor("#e8f5e9"),
    QColor("#fff3e0"),
    QColor("#f3e5f5"),
    QColor("#e0f7fa"),
    QColor("#fce4ec"),
    QColor("#f1f8e9"),
    QColor("#ede7f6"),
)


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


# ----------------------------------------------------------------------
# Tab 1: Channels & Physical Topology
# ----------------------------------------------------------------------


class ChannelsTab(QWidget):
    """Display ComM <-> CanSM <-> CanIf <-> CanController <-> CanTrcv channel topology."""

    navigate_requested = Signal(str)

    def __init__(self, service: CommunicationWorkbenchService, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.service = service
        self._rows: List[CommChannelRow] = []

        layout = QVBoxLayout(self)
        top_bar = QHBoxLayout()
        info = QLabel("展示物理通信通道控制链（ComM ↔ CanSM ↔ CanIf ↔ Can ↔ CanTrcv）。如需调整波特率与位时序，点击定位到 Can 模块并使用 🔢 计算器。")
        info.setStyleSheet("color: #57606a;")
        info.setWordWrap(True)
        top_bar.addWidget(info, 1)

        self.locate_btn = QPushButton("在基础编辑器中定位")
        self.locate_btn.setEnabled(False)
        self.locate_btn.clicked.connect(self._on_locate)
        top_bar.addWidget(self.locate_btn)
        layout.addLayout(top_bar)

        self.table = QTableWidget(0, 10)
        self.table.setHorizontalHeaderLabels([
            "通道名称",
            "总线类型",
            "Channel ID",
            "NM 策略",
            "CanSM 网络",
            "CanIf 控制器",
            "Can 控制器 (硬件)",
            "波特率 (kbps)",
            "收发模式 (Rx/Tx)",
            "CanTrcv / 链路状态",
        ])
        _configure_table(self.table)
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.ResizeToContents)
        self.table.horizontalHeader().setSectionResizeMode(6, QHeaderView.ResizeToContents)
        self.table.itemSelectionChanged.connect(self._on_sel_changed)
        layout.addWidget(self.table)

        self.reload()

    def reload(self) -> None:
        self._rows = self.service.list_channel_rows()
        self.table.setRowCount(len(self._rows))
        for r_idx, row in enumerate(self._rows):
            baud_txt = "-"
            if row.baudrate_kbps is not None:
                if row.baudrate_kbps <= 0:
                    baud_txt = "0 (未配置)"
                elif row.baudrate_estimated:
                    baud_txt = f"~{row.baudrate_kbps:g} (按时序估算)"
                else:
                    baud_txt = f"{row.baudrate_kbps:g}"
                if row.fd_baudrate_kbps is not None and row.fd_baudrate_kbps > 0:
                    baud_txt += f" / FD {row.fd_baudrate_kbps:g}"
            proc_txt = f"{row.rx_processing or '-'} / {row.tx_processing or '-'}"
            trcv_txt = row.trcv_channel_name or "-"
            if row.trcv_init_state:
                trcv_txt += f" ({row.trcv_init_state})"
            if row.has_broken_link:
                trcv_txt = f"⚠️ 链路不完整 | {trcv_txt}"

            items = [
                _ro_item(row.channel_name, bold=True),
                _ro_item(row.bus_type),
                _ro_item("-" if row.comm_channel_id is None else str(row.comm_channel_id)),
                _ro_item(row.nm_variant),
                _ro_item(row.cansm_network_name or "-"),
                _ro_item(row.canif_ctrl_name or "-"),
                _ro_item(
                    f"{row.can_controller_name or '-'} ({row.hardware_channel or '-'})"
                    if row.can_controller_name
                    else "-"
                ),
                _ro_item(baud_txt),
                _ro_item(proc_txt),
                _ro_item(trcv_txt, color=_WARN_COLOR if row.has_broken_link else _OK_COLOR),
            ]
            items[0].setData(Qt.UserRole, row.primary_container_path)
            for c_idx, it in enumerate(items):
                if it.text() and it.text() != "-":
                    it.setToolTip(it.text())
                self.table.setItem(r_idx, c_idx, it)
        self.table.resizeColumnsToContents()
        self._on_sel_changed()

    def _on_sel_changed(self) -> None:
        rows = self.table.selectionModel().selectedRows()
        if not rows:
            self.locate_btn.setEnabled(False)
            return
        idx = rows[0].row()
        path = self._rows[idx].primary_container_path if 0 <= idx < len(self._rows) else ""
        self.locate_btn.setEnabled(bool(path))

    def _on_locate(self) -> None:
        rows = self.table.selectionModel().selectedRows()
        if not rows:
            return
        idx = rows[0].row()
        if 0 <= idx < len(self._rows) and self._rows[idx].primary_container_path:
            self.navigate_requested.emit(self._rows[idx].primary_container_path)


# ----------------------------------------------------------------------
# Tab 2: End-to-End Messages & Inline Editor
# ----------------------------------------------------------------------


class MessagesTab(QWidget):
    """Display TX/RX CAN messages end-to-end with inline CAN ID / DLC / period editing."""

    config_changed = Signal()
    navigate_requested = Signal(str)
    inspect_signals_requested = Signal(str)

    def __init__(self, service: CommunicationWorkbenchService, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.service = service
        self._all_rows: List[CommMessageRow] = []
        self._visible_rows: List[CommMessageRow] = []
        self._loading = False

        layout = QVBoxLayout(self)

        msg_hint = QLabel("聚合 Com ↔ EcuC(上层) ↔ PduR ↔ EcuC(下层) ↔ CanIf 端到端链路；修改 DLC 会自动同步上下层 EcuC PduLength。")
        msg_hint.setStyleSheet("color: #57606a;")
        msg_hint.setWordWrap(True)
        layout.addWidget(msg_hint)

        # Filter bar
        flt = QHBoxLayout()
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("搜索报文名、CAN ID（如 0x224）或 PDU...")
        self.search_edit.textChanged.connect(self._apply_filters)
        flt.addWidget(self.search_edit, 1)

        self.direction_combo = QComboBox()
        self.direction_combo.addItem("全部方向", "")
        self.direction_combo.addItem("TX (发送)", "TX")
        self.direction_combo.addItem("RX (接收)", "RX")
        self.direction_combo.currentIndexChanged.connect(self._apply_filters)
        flt.addWidget(self.direction_combo)

        self.category_combo = QComboBox()
        self.category_combo.addItem("全部分类", "")
        self.category_combo.addItem("COM 信号报文", "COM")
        self.category_combo.addItem("DIAG_TP 诊断", "DIAG_TP")
        self.category_combo.addItem("GATEWAY 网关转发", "GATEWAY")
        self.category_combo.addItem("ORPHAN 断链/未映射", "ORPHAN")
        self.category_combo.currentIndexChanged.connect(self._apply_filters)
        flt.addWidget(self.category_combo)

        self.only_issues_check = QCheckBox("仅显示异常")
        self.only_issues_check.toggled.connect(self._apply_filters)
        flt.addWidget(self.only_issues_check)

        self.recompute_btn = QPushButton("一键重排 HandleId")
        self.recompute_btn.setToolTip(
            "按 AUTOSAR 命名空间（CanIf TX/RX、PduR IF/TP 与方向、ComIPdu TX/RX、ComSignal 方向）各自重排为 0..N-1 连续下标"
        )
        self.recompute_btn.clicked.connect(self._on_recompute_ids)
        flt.addWidget(self.recompute_btn)

        self.signals_btn = QPushButton("查看信号位图")
        self.signals_btn.setEnabled(False)
        self.signals_btn.clicked.connect(self._on_open_signals)
        flt.addWidget(self.signals_btn)

        self.locate_btn = QPushButton("在基础编辑器中定位")
        self.locate_btn.setEnabled(False)
        self.locate_btn.clicked.connect(self._on_locate)
        flt.addWidget(self.locate_btn)

        layout.addLayout(flt)

        # Messages table
        self.table = QTableWidget(0, 11)
        self.table.setHorizontalHeaderLabels([
            "方向",
            "分类",
            "报文名称",
            "CAN ID",
            "帧类型",
            "CanIf DLC",
            "EcuC PDU 长度",
            "发送模式",
            "周期 (ms)",
            "所属通道",
            "信号数 / 链路状态",
        ])
        _configure_table(self.table)
        self.table.horizontalHeader().setSectionResizeMode(2, QHeaderView.Stretch)
        self.table.itemSelectionChanged.connect(self._on_selection_changed)
        self.table.cellDoubleClicked.connect(lambda _r, _c: self._on_open_signals())
        layout.addWidget(self.table, 1)

        # Inline edit bar
        edit_box = QGroupBox("选中报文快速编辑（同步更新 CanIf / EcuC / Com）")
        eb_layout = QHBoxLayout(edit_box)

        eb_layout.addWidget(QLabel("CAN ID:"))
        self.edit_can_id = QLineEdit()
        self.edit_can_id.setFixedWidth(96)
        self.edit_can_id.setPlaceholderText("0x123")
        eb_layout.addWidget(self.edit_can_id)

        eb_layout.addWidget(QLabel("帧类型:"))
        self.combo_id_type = QComboBox()
        for t in CAN_ID_TYPES:
            self.combo_id_type.addItem(t, t)
        self.combo_id_type.setToolTip(
            "STANDARD_CAN：ID 0..0x7FF、DLC 0..8；EXTENDED_CAN：ID 0..0x1FFFFFFF、DLC 0..8；*_FD_CAN：DLC 可达 64"
        )
        eb_layout.addWidget(self.combo_id_type)

        eb_layout.addWidget(QLabel("DLC:"))
        self.spin_dlc = QSpinBox()
        self.spin_dlc.setRange(0, 64)
        self.spin_dlc.setToolTip("经典 CAN 为 0..8，CAN FD 为 0..64；修改后同步更新 CanIf DLC 与关联的 EcuC PduLength")
        eb_layout.addWidget(self.spin_dlc)

        eb_layout.addWidget(QLabel("发送模式:"))
        self.combo_tx_mode = QComboBox()
        self.combo_tx_mode.addItem("(不修改)", "")
        for m in COM_TX_MODES:
            self.combo_tx_mode.addItem(m, m)
        self.combo_tx_mode.setToolTip(
            "PERIODIC：周期发送；DIRECT：仅事件触发；MIXED：周期+事件触发；NONE：不发送（仅 PERIODIC/MIXED 使用周期）"
        )
        self.combo_tx_mode.currentIndexChanged.connect(self._sync_cycle_editor_enabled)
        eb_layout.addWidget(self.combo_tx_mode)

        eb_layout.addWidget(QLabel("周期(ms):"))
        self.spin_cycle_ms = QDoubleSpinBox()
        self.spin_cycle_ms.setRange(0.0, 600000.0)
        self.spin_cycle_ms.setDecimals(2)
        self.spin_cycle_ms.setSingleStep(10.0)
        self.spin_cycle_ms.setToolTip("仅 TX 且模式为 PERIODIC / MIXED 时启用，写入 ComTxModeTimePeriod（自动换算为秒）")
        eb_layout.addWidget(self.spin_cycle_ms)

        self.apply_btn = QPushButton("应用报文修改")
        self.apply_btn.setEnabled(False)
        self.apply_btn.clicked.connect(self._on_apply_edit)
        eb_layout.addWidget(self.apply_btn)
        eb_layout.addStretch()

        layout.addWidget(edit_box)
        self.reload()

    def reload(self) -> None:
        self._all_rows = self.service.list_message_rows()
        self._apply_filters()

    @staticmethod
    def _is_zero_period_tx(r: CommMessageRow) -> bool:
        return bool(
            r.direction == "TX"
            and r.com_ipdu_name
            and r.tx_mode.upper() in ("PERIODIC", "MIXED")
            and (r.cycle_time_ms is None or r.cycle_time_ms <= 0)
        )

    def _row_has_issue(self, r: CommMessageRow) -> bool:
        return bool(
            r.has_can_id_duplicate
            or r.has_handle_id_duplicate
            or r.has_length_mismatch
            or r.has_broken_chain
            or self._is_zero_period_tx(r)
        )

    def _apply_filters(self) -> None:
        q = self.search_edit.text().strip().lower()
        dir_flt = self.direction_combo.currentData() or ""
        cat_flt = self.category_combo.currentData() or ""
        only_issues = self.only_issues_check.isChecked()

        self._visible_rows = []
        for r in self._all_rows:
            if dir_flt and r.direction != dir_flt:
                continue
            if cat_flt and r.category != cat_flt:
                continue
            if only_issues and not self._row_has_issue(r):
                continue
            if q:
                hay = f"{r.name} {r.can_id_hex} {r.canif_pdu_name} {r.com_ipdu_name} {r.pdur_path_name}".lower()
                if q not in hay:
                    continue
            self._visible_rows.append(r)

        self._loading = True
        try:
            self.table.setRowCount(len(self._visible_rows))
            for idx, r in enumerate(self._visible_rows):
                err_tags: List[str] = []
                if r.has_can_id_duplicate:
                    err_tags.append("CAN ID 冲突")
                if r.has_handle_id_duplicate:
                    err_tags.append("句柄冲突")

                if err_tags:
                    tag_str = " / ".join(err_tags)
                    if r.category == "DIAG_TP":
                        status_txt = f"❌ {tag_str} | 诊断 TP"
                    elif r.category == "GATEWAY":
                        status_txt = f"❌ {tag_str} | 网关转发"
                    else:
                        status_txt = f"❌ {tag_str} ({r.signal_count} 信号)"
                    st_color = _ERROR_COLOR
                elif r.has_length_mismatch:
                    status_txt = f"❌ 长度不一致 ({r.signal_count} 信号)"
                    st_color = _ERROR_COLOR
                elif self._is_zero_period_tx(r):
                    status_txt = f"⚠️ 周期为 0 ({r.signal_count} 信号)"
                    st_color = _WARN_COLOR
                elif r.has_broken_chain:
                    status_txt = f"⚠️ 链路不完整 ({r.signal_count} 信号)"
                    st_color = _WARN_COLOR
                elif r.category == "DIAG_TP":
                    status_txt = f"诊断 TP ({r.cantp_nsdu_name or 'CanTp'})"
                    st_color = _MUTED_COLOR
                elif r.category == "GATEWAY":
                    status_txt = f"网关转发 ({r.pdur_path_name or 'PduR'})"
                    st_color = _OK_COLOR
                else:
                    status_txt = f"✅ {r.signal_count} 信号 | 链路完整"
                    st_color = _OK_COLOR

                cycle_txt = f"{r.cycle_time_ms:g}" if r.cycle_time_ms is not None else "-"
                items = [
                    _ro_item(r.direction, bold=True),
                    _ro_item(r.category),
                    _ro_item(r.name),
                    _ro_item(r.can_id_hex, bold=True),
                    _ro_item(r.can_id_type if r.canif_pdu_name else "-"),
                    _ro_item("-" if r.canif_dlc is None else str(r.canif_dlc)),
                    _ro_item("-" if r.ecuc_pdu_length is None else str(r.ecuc_pdu_length)),
                    _ro_item(r.tx_mode or "-"),
                    _ro_item(cycle_txt),
                    _ro_item(r.channel_name or "-"),
                    _ro_item(status_txt, color=st_color),
                ]
                for c_idx, it in enumerate(items):
                    self.table.setItem(idx, c_idx, it)
        finally:
            self._loading = False
        self._on_selection_changed()

    def _current_row(self) -> Optional[CommMessageRow]:
        sel = self.table.selectionModel().selectedRows()
        if not sel:
            return None
        idx = sel[0].row()
        if 0 <= idx < len(self._visible_rows):
            return self._visible_rows[idx]
        return None

    def _sync_cycle_editor_enabled(self) -> None:
        row = self._current_row()
        is_tx_com = bool(row is not None and row.com_ipdu_name and row.direction == "TX")
        eff_mode = (self.combo_tx_mode.currentData() or (row.tx_mode if row else "") or "").upper()
        self.spin_cycle_ms.setEnabled(is_tx_com and eff_mode in ("PERIODIC", "MIXED"))

    def _on_selection_changed(self) -> None:
        if self._loading:
            return
        row = self._current_row()
        has_row = row is not None
        self.apply_btn.setEnabled(has_row and bool(row.canif_pdu_name or row.com_ipdu_name))
        self.locate_btn.setEnabled(has_row and bool(row.primary_container_path))
        self.signals_btn.setEnabled(has_row and bool(row.com_ipdu_name))
        if row is None:
            self._sync_cycle_editor_enabled()
            return

        has_canif = bool(row.canif_pdu_name)
        self.edit_can_id.setEnabled(has_canif)
        self.combo_id_type.setEnabled(has_canif)
        self.spin_dlc.setEnabled(has_canif or bool(row.ecuc_upper_pdu_name))
        self.edit_can_id.setText(row.can_id_hex if row.can_id is not None else "")
        it_idx = self.combo_id_type.findData(row.can_id_type)
        if it_idx >= 0:
            self.combo_id_type.setCurrentIndex(it_idx)
        dlc_val = row.canif_dlc if row.canif_dlc is not None else (row.ecuc_pdu_length or 8)
        self.spin_dlc.setValue(int(dlc_val))

        is_tx_com = bool(row.com_ipdu_name and row.direction == "TX")
        self.combo_tx_mode.setEnabled(is_tx_com)
        tm_idx = self.combo_tx_mode.findData(row.tx_mode) if row.tx_mode else 0
        self.combo_tx_mode.setCurrentIndex(tm_idx if tm_idx >= 0 else 0)
        self.spin_cycle_ms.setValue(float(row.cycle_time_ms or 0.0))
        self._sync_cycle_editor_enabled()

    def _on_apply_edit(self) -> None:
        row = self._current_row()
        if row is None:
            return
        can_id_val: Optional[int] = None
        can_id_type_val: Optional[str] = None
        if row.canif_pdu_name:
            raw_id = self.edit_can_id.text().strip()
            if raw_id and raw_id != "-":
                try:
                    can_id_val = int(raw_id, 0)
                except ValueError:
                    QMessageBox.warning(self, "输入无效", f"无效的 CAN ID: {raw_id}")
                    return
            can_id_type_val = self.combo_id_type.currentData()

        selected_mode = self.combo_tx_mode.currentData() or ""
        tx_mode_val: Optional[str] = None
        if row.com_ipdu_name and row.direction == "TX" and selected_mode and selected_mode != (row.tx_mode or ""):
            tx_mode_val = selected_mode

        eff_mode = (selected_mode or row.tx_mode or "").upper()
        cycle_val: Optional[float] = None
        if (
            row.com_ipdu_name
            and row.direction == "TX"
            and self.spin_cycle_ms.isEnabled()
            and eff_mode in ("PERIODIC", "MIXED")
        ):
            new_cycle = self.spin_cycle_ms.value()
            if row.cycle_time_ms is None:
                if new_cycle > 0 or tx_mode_val is not None:
                    cycle_val = new_cycle
            elif abs(new_cycle - float(row.cycle_time_ms)) > 1e-9:
                cycle_val = new_cycle

        sel_key = (row.direction, row.canif_pdu_name, row.com_ipdu_name, row.name)
        try:
            self.service.update_message_properties(
                row.canif_pdu_name or None,
                row.com_ipdu_name or None,
                can_id=can_id_val,
                can_id_type=can_id_type_val,
                dlc=self.spin_dlc.value(),
                tx_mode=tx_mode_val,
                cycle_time_ms=cycle_val,
            )
        except (PreLockedError, ValueError) as exc:
            QMessageBox.warning(self, "无法修改报文", str(exc))
            return

        self.reload()
        for r_idx, r in enumerate(self._visible_rows):
            if (
                (sel_key[1] and r.canif_pdu_name == sel_key[1])
                or (sel_key[2] and r.com_ipdu_name == sel_key[2])
                or (r.direction == sel_key[0] and r.name == sel_key[3])
            ):
                self.table.selectRow(r_idx)
                break
        self.config_changed.emit()

    def _on_recompute_ids(self) -> None:
        from PySide6.QtWidgets import QDialog

        from .auto_fix_confirm_dialog import AutoFixConfirmDialog, AutoFixItem

        plan = self.service.preview_recompute_handle_ids()
        if not plan:
            QMessageBox.information(
                self,
                "重排 HandleId",
                "所有通信模块的 HandleId 均已连续无冲突，无需重排。",
            )
            return

        items = []
        for idx, (mod, changes) in enumerate(plan.items()):
            preview_lines = [
                f"• {cname}.{pname}：{'未配置' if old is None else old} → {new}"
                for cname, pname, old, new in changes[:15]
            ]
            if len(changes) > 15:
                preview_lines.append(f"• …… 以及另外 {len(changes) - 15} 项句柄变更")
            items.append(
                AutoFixItem(
                    item_id=f"recompute_handle:{mod}:{idx}",
                    title=f"重排 {mod} HandleId ({len(changes)} 项)",
                    severity="warning",
                    code="HANDLE_ID_RECOMPUTE",
                    module_name=mod,
                    location=f"/{mod}",
                    cause=f"{mod} 模块内存在 HandleId 重复、空洞或非 0..N-1 连续编号，可能导致路由/回调句柄冲突。",
                    plan="按命名空间重新分配连续的 0..N-1 HandleId：\n" + "\n".join(preview_lines),
                    risk_note="仅修改工作台内存配置，点击工作台「确定」提交到撤销栈（Ctrl+Z 可回退），点「取消」或「恢复」可回滚；受 Pre-Compile 锁保护项将被跳过。",
                    payload=mod,
                )
            )

        dialog = AutoFixConfirmDialog(items, batch=len(items) > 1, parent=self)
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return
        selected_mods = [it.payload for it in dialog.selected_items() if it.payload]
        if not selected_mods:
            return

        counts = self.service.recompute_handle_ids(modules=selected_mods)
        total = sum(counts.values())
        self.reload()
        if total > 0:
            self.config_changed.emit()
        QMessageBox.information(self, "重排 HandleId", f"已重排并更新 {total} 个句柄 ID（{counts}）。")

    def _on_locate(self) -> None:
        row = self._current_row()
        if row and row.primary_container_path:
            self.navigate_requested.emit(row.primary_container_path)

    def _on_open_signals(self) -> None:
        row = self._current_row()
        if row and row.com_ipdu_name:
            self.inspect_signals_requested.emit(row.com_ipdu_name)


# ----------------------------------------------------------------------
# Tab 3: Signal Matrix & 8xN Visual Bit Layout Grid
# ----------------------------------------------------------------------


class SignalsTab(QWidget):
    """ComSignal editor paired with an 8xN Motorola/Intel bit occupancy visualization."""

    config_changed = Signal()
    navigate_requested = Signal(str)

    def __init__(self, service: CommunicationWorkbenchService, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.service = service
        self._all_rows: List[CommSignalRow] = []
        self._visible_rows: List[CommSignalRow] = []
        self._loading = False

        layout = QVBoxLayout(self)

        sig_hint = QLabel("ComSignal 与 ComIPdu 同级定义并经 ComIPduSignalRef 挂载；可在下方 8×N 位域图直观核对 Motorola/Intel 排位与越界重叠。")
        sig_hint.setStyleSheet("color: #57606a;")
        sig_hint.setWordWrap(True)
        layout.addWidget(sig_hint)

        # Filter bar
        flt = QHBoxLayout()
        flt.addWidget(QLabel("所属 ComIPdu:"))
        self.ipdu_combo = QComboBox()
        self.ipdu_combo.currentIndexChanged.connect(self._apply_filters)
        flt.addWidget(self.ipdu_combo)

        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("搜索信号名...")
        self.search_edit.textChanged.connect(self._apply_filters)
        flt.addWidget(self.search_edit, 1)

        self.only_issues_check = QCheckBox("仅显示位域冲突")
        self.only_issues_check.toggled.connect(self._apply_filters)
        flt.addWidget(self.only_issues_check)

        self.locate_btn = QPushButton("在基础编辑器中定位")
        self.locate_btn.setEnabled(False)
        self.locate_btn.clicked.connect(self._on_locate)
        flt.addWidget(self.locate_btn)
        layout.addLayout(flt)

        vsplit = QSplitter(Qt.Vertical)

        # Signal matrix table
        self.table = QTableWidget(0, 11)
        self.table.setHorizontalHeaderLabels([
            "信号名称",
            "所属 ComIPdu",
            "方向",
            "起始位",
            "位长",
            "字节序",
            "数据类型",
            "初值",
            "发送属性 / 超时",
            "位域状态",
            "SWC 端口 / SystemSignal",
        ])
        _configure_table(self.table)
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        self.table.itemSelectionChanged.connect(self._on_signal_selected)
        vsplit.addWidget(self.table)

        # Bottom area: 8xN Bit Grid + inline editor
        bottom = QSplitter(Qt.Horizontal)

        grid_box = QGroupBox("帧位域布局图（Byte × Bit 7..0）")
        gl = QVBoxLayout(grid_box)
        self.grid_info_label = QLabel("请选择或筛选 ComIPdu 查看位域占用")
        self.grid_info_label.setStyleSheet("color: #57606a; font-size: 11px;")
        gl.addWidget(self.grid_info_label)

        self.bit_grid_table = QTableWidget(8, 8)
        self.bit_grid_table.setHorizontalHeaderLabels([f"Bit {b}" for b in range(7, -1, -1)])
        self.bit_grid_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.bit_grid_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        gl.addWidget(self.bit_grid_table)
        legend = QLabel("图例：彩色块 = 单信号占用  |  红底 ⚠️ = 位域重叠  |  橙底文字 = 超出报文 DLC  |  BIG_ENDIAN 从 MSB 向低位跨字节，LITTLE_ENDIAN 从 LSB 递增")
        legend.setStyleSheet("color: #57606a; font-size: 11px;")
        legend.setWordWrap(True)
        gl.addWidget(legend)
        bottom.addWidget(grid_box)

        edit_box = QGroupBox("选中信号属性编辑")
        el = QVBoxLayout(edit_box)
        form = QGridLayout()

        self.spin_bit_pos = QSpinBox()
        self.spin_bit_pos.setRange(0, 511)
        self.spin_bit_pos.setToolTip("线性起始位 pos = Byte×8 + Bit；BIG_ENDIAN 指向最高位 MSB，LITTLE_ENDIAN 指向最低位 LSB")
        self.spin_bit_size = QSpinBox()
        self.spin_bit_size.setRange(1, 512)
        self.spin_bit_size.setToolTip("信号位宽（支持 CAN FD 长信号最大 512 位 = 64 字节）")

        self.combo_endian = QComboBox()
        for e in COM_ENDIANNESS:
            self.combo_endian.addItem(e, e)
        self.combo_endian.setToolTip("BIG_ENDIAN (Motorola @0)：字节内 Bit7→0 后进下一字节 Bit7；LITTLE_ENDIAN (Intel @1)：线性位号依次 +1")

        self.combo_sig_type = QComboBox()
        for st in COM_SIGNAL_TYPES:
            self.combo_sig_type.addItem(st, st)

        self.edit_init_val = QLineEdit("0")

        self.combo_transfer = QComboBox()
        for tp in COM_TRANSFER_PROPS:
            self.combo_transfer.addItem(tp, tp)
        self.combo_transfer.setToolTip("PENDING：随周期发送；TRIGGERED：写入即触发发送；TRIGGERED_ON_CHANGE：值变化时触发（仅 TX 信号可编辑）")

        self.spin_timeout = QDoubleSpinBox()
        self.spin_timeout.setRange(0.0, 3600.0)
        self.spin_timeout.setDecimals(3)
        self.spin_timeout.setSingleStep(0.01)
        self.spin_timeout.setSpecialValueText("(未配置)")
        self.spin_timeout.setToolTip("接收超时监控秒数；设为 0 / (未配置) 表示不启用并清除 ComTimeout 参数")

        form.addWidget(QLabel("起始位 (ComBitPosition):"), 0, 0)
        form.addWidget(self.spin_bit_pos, 0, 1)
        form.addWidget(QLabel("位长 (ComBitSize):"), 1, 0)
        form.addWidget(self.spin_bit_size, 1, 1)
        form.addWidget(QLabel("字节序:"), 2, 0)
        form.addWidget(self.combo_endian, 2, 1)
        form.addWidget(QLabel("类型:"), 3, 0)
        form.addWidget(self.combo_sig_type, 3, 1)
        form.addWidget(QLabel("初始值:"), 4, 0)
        form.addWidget(self.edit_init_val, 4, 1)
        form.addWidget(QLabel("发送属性:"), 5, 0)
        form.addWidget(self.combo_transfer, 5, 1)
        form.addWidget(QLabel("超时 (s):"), 6, 0)
        form.addWidget(self.spin_timeout, 6, 1)
        el.addLayout(form)

        self.apply_sig_btn = QPushButton("应用信号修改")
        self.apply_sig_btn.setEnabled(False)
        self.apply_sig_btn.clicked.connect(self._on_apply_signal)
        el.addWidget(self.apply_sig_btn)
        el.addStretch()
        bottom.addWidget(edit_box)
        bottom.setStretchFactor(0, 3)
        bottom.setStretchFactor(1, 1)

        vsplit.addWidget(bottom)
        vsplit.setStretchFactor(0, 2)
        vsplit.setStretchFactor(1, 2)
        layout.addWidget(vsplit)

        self.reload()

    def focus_ipdu(self, ipdu_name: str) -> None:
        self.search_edit.clear()
        self.only_issues_check.setChecked(False)
        idx = self.ipdu_combo.findData(ipdu_name)
        if idx >= 0:
            self.ipdu_combo.setCurrentIndex(idx)
        self._render_bit_grid(ipdu_name)

    def reload(self) -> None:
        self._all_rows = self.service.list_signal_rows()
        prev_ipdu = self.ipdu_combo.currentData() or ""
        ipdus = sorted({r.ipdu_name for r in self._all_rows if r.ipdu_name})
        self.ipdu_combo.blockSignals(True)
        self.ipdu_combo.clear()
        self.ipdu_combo.addItem("全部报文 (信号总览)", "")
        for ipdu in ipdus:
            self.ipdu_combo.addItem(ipdu, ipdu)
        idx = self.ipdu_combo.findData(prev_ipdu)
        self.ipdu_combo.setCurrentIndex(idx if idx >= 0 else 0)
        self.ipdu_combo.blockSignals(False)
        self._apply_filters()

    def _apply_filters(self) -> None:
        ipdu_flt = self.ipdu_combo.currentData() or ""
        q = self.search_edit.text().strip().lower()
        only_issues = self.only_issues_check.isChecked()

        self._visible_rows = []
        for r in self._all_rows:
            if ipdu_flt and r.ipdu_name != ipdu_flt:
                continue
            if only_issues and not (r.has_overlap or r.out_of_bounds):
                continue
            if (
                q
                and q not in r.signal_name.lower()
                and q not in r.ipdu_name.lower()
                and q not in (r.swc_port or "").lower()
                and q not in (r.system_signal_name or "").lower()
            ):
                continue
            self._visible_rows.append(r)

        self._loading = True
        try:
            self.table.setRowCount(len(self._visible_rows))
            for idx, r in enumerate(self._visible_rows):
                if r.direction == "RX":
                    tp_txt = f"T={r.timeout_sec:g}s" if r.timeout_sec is not None else "-"
                else:
                    tp_txt = r.transfer_property
                    if r.timeout_sec is not None:
                        tp_txt += f" | T={r.timeout_sec:g}s"
                if r.has_overlap and r.out_of_bounds:
                    st_txt, st_col = "❌ 重叠且越界", _ERROR_COLOR
                elif r.has_overlap:
                    st_txt, st_col = "❌ 位域重叠", _ERROR_COLOR
                elif r.out_of_bounds:
                    st_txt, st_col = "❌ 超出 DLC", _ERROR_COLOR
                else:
                    st_txt, st_col = "✅ 正常", _OK_COLOR

                if r.swc_port:
                    swc_item = _ro_item(r.swc_port)
                    if r.system_signal_name:
                        swc_item.setToolTip(f"SWC: {r.swc_port}\nSystemSignal: {r.system_signal_name}")
                elif r.system_signal_name:
                    swc_item = _ro_item(f"(SysSig) {r.system_signal_name}", color=_MUTED_COLOR)
                    swc_item.setToolTip(f"SystemSignal: {r.system_signal_ref or r.system_signal_name}")
                else:
                    swc_item = _ro_item("-", color=_MUTED_COLOR)

                items = [
                    _ro_item(r.signal_name, bold=True),
                    _ro_item(r.ipdu_name or "-"),
                    _ro_item(r.direction or "-"),
                    _ro_item("-" if r.bit_position is None else str(r.bit_position)),
                    _ro_item("-" if r.bit_size is None else str(r.bit_size)),
                    _ro_item(r.endianness),
                    _ro_item(r.signal_type),
                    _ro_item(r.init_value),
                    _ro_item(tp_txt),
                    _ro_item(st_txt, color=st_col),
                    swc_item,
                ]
                for c_idx, it in enumerate(items):
                    self.table.setItem(idx, c_idx, it)
        finally:
            self._loading = False

        if ipdu_flt:
            self._render_bit_grid(ipdu_flt)
        elif self._visible_rows and self._visible_rows[0].ipdu_name:
            self._render_bit_grid(self._visible_rows[0].ipdu_name)
        else:
            self._render_bit_grid("")
        self._on_signal_selected()

    def _current_row(self) -> Optional[CommSignalRow]:
        sel = self.table.selectionModel().selectedRows()
        if not sel:
            return None
        idx = sel[0].row()
        if 0 <= idx < len(self._visible_rows):
            return self._visible_rows[idx]
        return None

    def _on_signal_selected(self) -> None:
        if self._loading:
            return
        row = self._current_row()
        self.apply_sig_btn.setEnabled(row is not None)
        self.locate_btn.setEnabled(row is not None and bool(row.container_path))
        if row is None:
            return
        self.spin_bit_pos.setValue(int(row.bit_position or 0))
        self.spin_bit_size.setValue(int(max(row.bit_size or 1, 1)))
        e_idx = self.combo_endian.findData(row.endianness)
        self.combo_endian.setCurrentIndex(e_idx if e_idx >= 0 else 0)
        st_idx = self.combo_sig_type.findData(row.signal_type)
        self.combo_sig_type.setCurrentIndex(st_idx if st_idx >= 0 else 0)
        self.edit_init_val.setText(row.init_value)
        is_rx = row.direction == "RX"
        self.combo_transfer.setEnabled(not is_rx)
        tp_idx = self.combo_transfer.findData(row.transfer_property)
        self.combo_transfer.setCurrentIndex(tp_idx if tp_idx >= 0 else 0)
        self.spin_timeout.setValue(float(row.timeout_sec or 0.0))
        if row.ipdu_name:
            self._render_bit_grid(row.ipdu_name, highlight_signal=row.signal_name)

    def _render_bit_grid(self, ipdu_name: str, *, highlight_signal: Optional[str] = None) -> None:
        if not ipdu_name:
            self.grid_info_label.setText("未选中 ComIPdu")
            self.bit_grid_table.setRowCount(0)
            return

        byte_len, grid, overlaps, oob = self.service.get_ipdu_bit_grid(ipdu_name)
        self.grid_info_label.setText(
            f"ComIPdu: {ipdu_name}  |  显示长度: {byte_len} Byte  |  "
            f"重叠信号: {len(overlaps)}  |  越界信号: {len(oob)}"
        )
        self.bit_grid_table.setRowCount(byte_len)
        self.bit_grid_table.setVerticalHeaderLabels([f"Byte {b}" for b in range(byte_len)])

        sig_colors: Dict[str, QColor] = {}
        for occupants in grid.values():
            for s in occupants:
                if s not in sig_colors:
                    sig_colors[s] = _SIG_PALETTE[len(sig_colors) % len(_SIG_PALETTE)]

        for byte_idx in range(byte_len):
            for bit_idx in range(7, -1, -1):
                col = 7 - bit_idx
                occupants = grid.get((byte_idx, bit_idx), [])
                if not occupants:
                    item = _ro_item(".", color=_MUTED_COLOR)
                    item.setBackground(_EMPTY_BG)
                elif len(occupants) > 1:
                    short_names = [s.split("_o", 1)[0][:10] for s in occupants]
                    item = _ro_item("⚠️ " + "/".join(short_names), color=_ERROR_COLOR, bold=True)
                    item.setBackground(_OVERLAP_BG)
                    item.setToolTip(f"Byte {byte_idx} Bit {bit_idx} 重叠: {', '.join(occupants)}")
                else:
                    sname = occupants[0]
                    short_s = sname.split("_o", 1)[0][:12]
                    is_hl = bool(highlight_signal and sname == highlight_signal)
                    is_oob = sname in oob
                    item = _ro_item(
                        short_s,
                        color=_ERROR_COLOR if is_oob else QColor("#1f2328"),
                        bold=is_hl or is_oob,
                    )
                    item.setBackground(_OOB_BG if is_oob else sig_colors[sname])
                    item.setToolTip(f"Byte {byte_idx} Bit {bit_idx}: {sname}")
                item.setTextAlignment(Qt.AlignCenter)
                self.bit_grid_table.setItem(byte_idx, col, item)

    def _on_apply_signal(self) -> None:
        row = self._current_row()
        if row is None:
            return
        timeout_val = self.spin_timeout.value()
        eff_timeout = None if (timeout_val <= 0 and row.timeout_sec is None) else timeout_val
        eff_transfer = self.combo_transfer.currentData() if self.combo_transfer.isEnabled() else None
        try:
            self.service.update_signal_properties(
                row.signal_name,
                bit_position=self.spin_bit_pos.value(),
                bit_size=self.spin_bit_size.value(),
                endianness=self.combo_endian.currentData(),
                signal_type=self.combo_sig_type.currentData(),
                init_value=self.edit_init_val.text().strip(),
                transfer_property=eff_transfer,
                timeout_sec=eff_timeout,
            )
        except (PreLockedError, ValueError) as exc:
            QMessageBox.warning(self, "无法修改信号", str(exc))
            return

        sel_sig = row.signal_name
        sel_ipdu = row.ipdu_name
        self.reload()
        selected_back = False
        for idx, r in enumerate(self._visible_rows):
            if r.signal_name == sel_sig:
                self.table.selectRow(idx)
                selected_back = True
                break
        if not selected_back and sel_ipdu:
            self._render_bit_grid(sel_ipdu, highlight_signal=sel_sig)
        self.config_changed.emit()

    def _on_locate(self) -> None:
        row = self._current_row()
        if row and row.container_path:
            self.navigate_requested.emit(row.container_path)


# ----------------------------------------------------------------------
# Tab 4: PduR Routing Matrix
# ----------------------------------------------------------------------


class PduRRoutingTab(QWidget):
    """View, add, update, and remove PduRRoutingPath entries."""

    config_changed = Signal()
    navigate_requested = Signal(str)

    def __init__(self, service: CommunicationWorkbenchService, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.service = service
        self._all_rows: List[PduRRoutingRow] = []
        self._visible_rows: List[PduRRoutingRow] = []

        outer_layout = QVBoxLayout(self)
        outer_layout.setContentsMargins(0, 0, 0, 0)
        self.sub_tabs = QTabWidget()
        outer_layout.addWidget(self.sub_tabs, 1)

        self.pdur_pane = QWidget()
        layout = QVBoxLayout(self.pdur_pane)

        pdur_hint = QLabel(
            "PduR 路由器通过引用 EcuC/EcucPduCollection/Pdu 串联上下层模块（IF 走 Com↔CanIf，TP 走 Dcm↔CanTp）；"
            "支持 1 对多组播/网关扇出（同一路径挂多个 PduRDestPdu），点击表格行可在下方回填修改或追加目的分支。"
        )
        pdur_hint.setStyleSheet("color: #57606a;")
        pdur_hint.setWordWrap(True)
        layout.addWidget(pdur_hint)

        top = QHBoxLayout()
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("搜索路由名、源/目的模块、PDU 或目的分支...")
        self.search_edit.textChanged.connect(self._apply_filters)
        top.addWidget(self.search_edit, 1)

        self.remove_dest_btn = QPushButton("删除选中目的")
        self.remove_dest_btn.setEnabled(False)
        self.remove_dest_btn.setToolTip("仅从 1 对多组播/网关路径中移除当前选中的 PduRDestPdu 分支")
        self.remove_dest_btn.clicked.connect(self._on_remove_dest)
        top.addWidget(self.remove_dest_btn)

        self.remove_btn = QPushButton("删除选中路由")
        self.remove_btn.setEnabled(False)
        self.remove_btn.clicked.connect(self._on_remove)
        top.addWidget(self.remove_btn)

        self.locate_btn = QPushButton("在基础编辑器中定位")
        self.locate_btn.setEnabled(False)
        self.locate_btn.clicked.connect(self._on_locate)
        top.addWidget(self.locate_btn)
        layout.addLayout(top)

        self.table = QTableWidget(0, 9)
        self.table.setHorizontalHeaderLabels([
            "路由路径 (PduRRoutingPath)",
            "通信类型",
            "方向",
            "CAN ID",
            "源模块",
            "源 EcuC PDU",
            "源 HandleId",
            "目的模块",
            "目的 EcuC PDU / 状态",
        ])
        _configure_table(self.table)
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        self.table.itemSelectionChanged.connect(self._on_selection_changed)
        layout.addWidget(self.table, 1)

        add_box = QGroupBox("新建 / 调整 PduR 路由路径")
        grid = QGridLayout(add_box)

        grid.addWidget(QLabel("路径名:"), 0, 0)
        self.edit_path_name = QLineEdit()
        self.edit_path_name.setPlaceholderText("NewMsg_Tx")
        grid.addWidget(self.edit_path_name, 0, 1)

        grid.addWidget(QLabel("方向:"), 0, 2)
        self.combo_direction = QComboBox()
        self.combo_direction.addItem("自动推断", "")
        self.combo_direction.addItem("TRANSMIT", "TRANSMIT")
        self.combo_direction.addItem("RECEIVE", "RECEIVE")
        self.combo_direction.setToolTip("自动推断：CanIf/CanTp→Com/Dcm 为 RECEIVE，Com/Dcm→CanIf/CanTp 为 TRANSMIT")
        grid.addWidget(self.combo_direction, 0, 3)

        grid.addWidget(QLabel("源模块:"), 0, 4)
        self.combo_src_mod = QComboBox()
        for m in ("Com", "CanIf", "CanTp", "Dcm"):
            self.combo_src_mod.addItem(m, m)
        grid.addWidget(self.combo_src_mod, 0, 5)

        grid.addWidget(QLabel("源PDU:"), 0, 6)
        self.edit_src_pdu = QLineEdit()
        self.edit_src_pdu.setPlaceholderText("EcuC Pdu 短名称")
        self.edit_src_pdu.setToolTip("填写 EcuC/EcucPduCollection 中的源 Pdu 短名称（而非模块全路径）")
        grid.addWidget(self.edit_src_pdu, 0, 7)

        grid.addWidget(QLabel("目的模块:"), 1, 0)
        self.combo_dest_mod = QComboBox()
        for m in ("CanIf", "Com", "CanTp", "Dcm"):
            self.combo_dest_mod.addItem(m, m)
        grid.addWidget(self.combo_dest_mod, 1, 1)

        grid.addWidget(QLabel("目的PDU:"), 1, 2)
        self.edit_dest_pdu = QLineEdit()
        self.edit_dest_pdu.setPlaceholderText("EcuC Pdu 短名称")
        self.edit_dest_pdu.setToolTip("填写 EcuC/EcucPduCollection 中的目的 Pdu 短名称；不存在时会标记为 ⚠️ 断链")
        grid.addWidget(self.edit_dest_pdu, 1, 3, 1, 2)

        btn_layout = QHBoxLayout()
        self.add_btn = QPushButton("添加路由")
        self.add_btn.setToolTip("新建 PduRRoutingPath 并按方向与 IF/TP 命名空间自动分配下一个空闲 HandleId")
        self.add_btn.clicked.connect(self._on_add_route)
        btn_layout.addWidget(self.add_btn)

        self.add_dest_btn = QPushButton("追加目的 (1对多)")
        self.add_dest_btn.setEnabled(False)
        self.add_dest_btn.setToolTip("向当前选中的 PduRRoutingPath 追加一个 PduRDestPdu 分支，实现 1 对多组播或 CAN 网关扇出")
        self.add_dest_btn.clicked.connect(self._on_add_dest)
        btn_layout.addWidget(self.add_dest_btn)

        self.update_btn = QPushButton("更新选中路由")
        self.update_btn.setEnabled(False)
        self.update_btn.setToolTip("用当前表单字段原地更新上方表格选中的路径或目的分支")
        self.update_btn.clicked.connect(self._on_update_route)
        btn_layout.addWidget(self.update_btn)
        btn_layout.addStretch()
        grid.addLayout(btn_layout, 1, 5, 1, 3)

        grid.setColumnStretch(1, 1)
        grid.setColumnStretch(5, 1)
        grid.setColumnStretch(7, 1)
        layout.addWidget(add_box)

        self.com_gw_widget = ComGwMappingWidget(self.service, self)
        self.com_gw_widget.config_changed.connect(self.config_changed.emit)
        self.com_gw_widget.navigate_requested.connect(self.navigate_requested.emit)

        self.sub_tabs.addTab(self.pdur_pane, "PduR PDU 路由")
        self.sub_tabs.addTab(self.com_gw_widget, "Com 信号网关 (ComGwMapping)")

        self.reload()

    def show_pdur_subtab(self) -> None:
        self.sub_tabs.setCurrentIndex(0)

    def show_com_gw_subtab(self) -> None:
        self.sub_tabs.setCurrentIndex(1)

    def reload(self) -> None:
        self._all_rows = self.service.list_pdur_routing_rows()
        self._apply_filters()
        self.com_gw_widget.reload()

    def _apply_filters(self) -> None:
        q = self.search_edit.text().strip().lower()
        self._visible_rows = []
        for r in self._all_rows:
            if q:
                hay = (
                    f"{r.path_name} {r.src_module} {r.src_pdu_name} "
                    f"{r.dest_module} {r.dest_pdu_name} {r.dest_container_name} {r.can_id_hex}"
                ).lower()
                if q not in hay:
                    continue
            self._visible_rows.append(r)

        self.table.setRowCount(len(self._visible_rows))
        for idx, r in enumerate(self._visible_rows):
            dest_txt = f"⚠️ 断链 | {r.dest_pdu_name}" if r.has_broken_ref else (r.dest_pdu_name or "-")
            path_txt = f"{r.path_name} [{r.dest_index}/{r.dest_count}]" if r.dest_count > 1 else r.path_name
            branch_tip = (
                f"路径: {r.path_name}\n"
                f"目的分支容器: {r.dest_container_name or '-'} ({r.dest_index}/{r.dest_count})\n"
                f"目的 HandleId: {'-' if r.dest_handle_id is None else r.dest_handle_id}"
            )
            items = [
                _ro_item(path_txt, bold=True),
                _ro_item(r.comm_type),
                _ro_item(r.direction or "-"),
                _ro_item(r.can_id_hex),
                _ro_item(r.src_module or "-"),
                _ro_item(r.src_pdu_name or "-"),
                _ro_item("-" if r.src_handle_id is None else str(r.src_handle_id)),
                _ro_item(r.dest_module or "-"),
                _ro_item(dest_txt, color=_WARN_COLOR if r.has_broken_ref else _OK_COLOR),
            ]
            items[0].setToolTip(branch_tip)
            items[8].setToolTip(branch_tip)
            for c_idx, it in enumerate(items):
                self.table.setItem(idx, c_idx, it)
        self._on_selection_changed()

    def _current_row(self) -> Optional[PduRRoutingRow]:
        sel = self.table.selectionModel().selectedRows()
        if not sel:
            return None
        idx = sel[0].row()
        if 0 <= idx < len(self._visible_rows):
            return self._visible_rows[idx]
        return None

    @staticmethod
    def _set_combo_data(combo: QComboBox, value: str) -> None:
        if not value:
            return
        idx = combo.findData(value)
        if idx < 0:
            combo.addItem(value, value)
            idx = combo.findData(value)
        if idx >= 0:
            combo.setCurrentIndex(idx)

    def _resolve_route_mode_and_dir(self, src_mod: str, dest_mod: str) -> Tuple[str, str]:
        direction = self.combo_direction.currentData() or self.service.infer_pdur_direction(src_mod, dest_mod)
        comm_type = (
            "TRANSPORT_PROTOCOL"
            if ("Tp" in str(src_mod) or "Tp" in str(dest_mod))
            else "COMMUNICATION_INTERFACE"
        )
        return comm_type, direction

    def _on_selection_changed(self) -> None:
        row = self._current_row()
        has_row = row is not None
        self.remove_btn.setEnabled(has_row)
        self.remove_dest_btn.setEnabled(has_row and row.dest_count > 1 and bool(row.dest_container_name))
        self.add_dest_btn.setEnabled(has_row)
        self.update_btn.setEnabled(has_row)
        self.locate_btn.setEnabled(has_row and bool(row.dest_container_path or row.container_path))
        if row is None:
            return
        self.edit_path_name.setText(row.path_name)
        self.edit_src_pdu.setText(row.src_pdu_name)
        self.edit_dest_pdu.setText(row.dest_pdu_name)
        self._set_combo_data(self.combo_src_mod, row.src_module)
        self._set_combo_data(self.combo_dest_mod, row.dest_module)
        dir_idx = self.combo_direction.findData(row.direction) if row.direction else 0
        self.combo_direction.setCurrentIndex(dir_idx if dir_idx >= 0 else 0)

    def _on_add_route(self) -> None:
        path_name = self.edit_path_name.text().strip()
        src_pdu = self.edit_src_pdu.text().strip()
        dest_pdu = self.edit_dest_pdu.text().strip()
        if not path_name or not src_pdu or not dest_pdu:
            QMessageBox.warning(self, "参数缺失", "请填写路径名、源 EcuC PDU 和目的 EcuC PDU。")
            return
        src_mod = self.combo_src_mod.currentData()
        dest_mod = self.combo_dest_mod.currentData()
        comm_type, direction = self._resolve_route_mode_and_dir(src_mod, dest_mod)
        try:
            self.service.add_pdur_routing_path(
                path_name, src_mod, src_pdu, dest_mod, dest_pdu, comm_type=comm_type, direction=direction
            )
        except (PreLockedError, ValueError) as exc:
            QMessageBox.warning(self, "添加路由失败", str(exc))
            return
        self.reload()
        self.config_changed.emit()

    def _on_add_dest(self) -> None:
        row = self._current_row()
        if row is None:
            return
        dest_pdu = self.edit_dest_pdu.text().strip()
        if not dest_pdu:
            QMessageBox.warning(self, "参数缺失", "请填写要追加的目的 EcuC PDU。")
            return
        dest_mod = self.combo_dest_mod.currentData()
        raw_dir = self.combo_direction.currentData() or None
        target_path = row.path_name
        try:
            new_dest = self.service.add_pdur_dest_pdu(
                target_path, dest_mod, dest_pdu, direction=raw_dir
            )
        except (PreLockedError, ValueError) as exc:
            QMessageBox.warning(self, "追加目的分支失败", str(exc))
            return
        self.reload()
        for r_idx, r in enumerate(self._visible_rows):
            if r.path_name == target_path and r.dest_container_name == new_dest.short_name:
                self.table.selectRow(r_idx)
                break
        self.config_changed.emit()

    def _on_update_route(self) -> None:
        row = self._current_row()
        if row is None:
            return
        src_pdu = self.edit_src_pdu.text().strip()
        dest_pdu = self.edit_dest_pdu.text().strip()
        if not src_pdu or not dest_pdu:
            QMessageBox.warning(self, "参数缺失", "请填写源 EcuC PDU 和目的 EcuC PDU。")
            return
        src_mod = self.combo_src_mod.currentData()
        dest_mod = self.combo_dest_mod.currentData()
        comm_type, direction = self._resolve_route_mode_and_dir(src_mod, dest_mod)
        target_name = row.path_name
        target_dest_name = row.dest_container_name
        try:
            if row.dest_count > 1:
                self.service.update_pdur_routing_path(
                    target_name,
                    src_module=src_mod,
                    src_pdu_leaf=src_pdu,
                    dest_module=dest_mod,
                    dest_pdu_leaf=dest_pdu,
                    comm_type=comm_type,
                    dest_name=target_dest_name or None,
                    dest_direction=direction,
                )
            else:
                self.service.update_pdur_routing_path(
                    target_name,
                    src_module=src_mod,
                    src_pdu_leaf=src_pdu,
                    dest_module=dest_mod,
                    dest_pdu_leaf=dest_pdu,
                    comm_type=comm_type,
                    direction=direction,
                    dest_name=target_dest_name or None,
                )
        except (PreLockedError, ValueError) as exc:
            QMessageBox.warning(self, "更新路由失败", str(exc))
            return
        self.reload()
        matched_idx = None
        for r_idx, r in enumerate(self._visible_rows):
            if r.path_name == target_name:
                if target_dest_name and r.dest_container_name == target_dest_name:
                    matched_idx = r_idx
                    break
                if matched_idx is None:
                    matched_idx = r_idx
        if matched_idx is not None:
            self.table.selectRow(matched_idx)
        self.config_changed.emit()

    def _on_remove_dest(self) -> None:
        row = self._current_row()
        if row is None or not row.dest_container_name:
            return
        target_path = row.path_name
        try:
            ok = self.service.remove_pdur_dest_pdu(target_path, row.dest_container_name)
        except (PreLockedError, ValueError) as exc:
            QMessageBox.warning(self, "删除目的分支失败", str(exc))
            return
        if ok:
            self.reload()
            for r_idx, r in enumerate(self._visible_rows):
                if r.path_name == target_path:
                    self.table.selectRow(r_idx)
                    break
            self.config_changed.emit()

    def _on_remove(self) -> None:
        row = self._current_row()
        if row is None:
            return
        try:
            ok = self.service.remove_pdur_routing_path(row.path_name)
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
        target_path = row.dest_container_path if (row.dest_count > 1 and row.dest_container_path) else row.container_path
        if target_path:
            self.navigate_requested.emit(target_path)


# ----------------------------------------------------------------------
# Tab 5: DBC Multi-Module Sync & Derivation
# ----------------------------------------------------------------------


_SYNC_ACTION_LABELS = {
    "create": ("新建", _OK_COLOR),
    "update": ("更新", QColor("#1f5fbf")),
    "unchanged": ("未变化", _MUTED_COLOR),
    "skip": ("跳过", _WARN_COLOR),
}


class DbcSyncTab(QWidget):
    """Select DBC + ECU node, preview multi-module diffs, and derive EcuC/CanIf/PduR/Com."""

    config_changed = Signal()

    def __init__(self, service: CommunicationWorkbenchService, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.service = service
        self._current_plan: Optional[DbcSyncPlan] = None

        outer_layout = QVBoxLayout(self)
        outer_layout.setContentsMargins(0, 0, 0, 0)
        self.sub_tabs = QTabWidget()
        sync_page = QWidget()
        layout = QVBoxLayout(sync_page)

        cfg_box = QGroupBox("通信矩阵导入与多模块自动派生")
        cl = QVBoxLayout(cfg_box)

        src_row = QHBoxLayout()
        src_row.addWidget(QLabel("输入源:"))
        self.rb_dbc = QRadioButton(".dbc 文件")
        self.rb_dbc.setChecked(True)
        self.rb_extract = QRadioButton("System Extract 目录")
        src_row.addWidget(self.rb_dbc)
        src_row.addWidget(self.rb_extract)
        src_row.addStretch(1)
        cl.addLayout(src_row)

        file_row = QHBoxLayout()
        self.file_row_label = QLabel("DBC 文件:")
        file_row.addWidget(self.file_row_label)
        self.edit_dbc_path = QLineEdit()
        self.edit_dbc_path.setPlaceholderText("选择 .dbc 文件路径...")
        self.edit_dbc_path.editingFinished.connect(self._load_dbc_metadata)
        file_row.addWidget(self.edit_dbc_path, 1)

        self.browse_btn = QPushButton("浏览...")
        self.browse_btn.clicked.connect(self._on_browse_dbc)
        file_row.addWidget(self.browse_btn)
        cl.addLayout(file_row)

        opt_row = QHBoxLayout()
        opt_row.addWidget(QLabel("本机 ECU 节点 (BU_):"))
        self.ecu_combo = QComboBox()
        self.ecu_combo.setToolTip("本机发送的报文派生为 TX，本机作为信号接收方的报文派生为 RX，其余节点间报文自动跳过")
        opt_row.addWidget(self.ecu_combo)

        opt_row.addWidget(QLabel("目标通道:"))
        self.channel_combo = QComboBox()
        opt_row.addWidget(self.channel_combo)

        self.chk_update_existing = QCheckBox("更新已存在报文/信号")
        self.chk_update_existing.setChecked(True)
        self.chk_update_existing.setToolTip("按报文名/CAN ID 匹配已有链条并差量更新 CAN ID、DLC、周期及信号定义")
        opt_row.addWidget(self.chk_update_existing)

        self.chk_include_diag = QCheckBox("包含诊断 TP 报文")
        self.chk_include_diag.setChecked(False)
        self.chk_include_diag.setToolTip("默认不勾选以免改动已有 CanTp/Dcm 诊断配置；需要从 DBC 同步诊断帧时勾选")
        opt_row.addWidget(self.chk_include_diag)

        self.chk_derive_ipdum = QCheckBox("复用报文派生 IpduM")
        self.chk_derive_ipdum.setChecked(True)
        self.chk_derive_ipdum.setToolTip("工程已加载 IpduM 时，将含 M/m<N> 复用信号的报文自动派生为 IpduM 通道及静/动态分段子 PDU")
        opt_row.addWidget(self.chk_derive_ipdum)

        self.preview_btn = QPushButton("预览派生差异")
        self.preview_btn.clicked.connect(self._on_preview_sync)
        opt_row.addWidget(self.preview_btn)

        self.apply_btn = QPushButton("执行多模块派生")
        self.apply_btn.setEnabled(False)
        self.apply_btn.clicked.connect(self._on_apply_sync)
        opt_row.addWidget(self.apply_btn)
        cl.addLayout(opt_row)

        dbc_hint = QLabel("原理：选定本机 ECU 后先对比差量再端到端派生 EcuC + CanIf + PduR + Com；不覆盖 Can 驱动波特率与硬件邮箱。")
        dbc_hint.setStyleSheet("color: #57606a; font-size: 11px;")
        dbc_hint.setWordWrap(True)
        cl.addWidget(dbc_hint)

        self.summary_label = QLabel("请选择 DBC 文件并点击「预览派生差异」。")
        self.summary_label.setStyleSheet("color: #57606a;")
        cl.addWidget(self.summary_label)

        layout.addWidget(cfg_box)

        self.preview_table = QTableWidget(0, 8)
        self.preview_table.setHorizontalHeaderLabels([
            "操作",
            "方向",
            "分类",
            "DBC 报文",
            "CAN ID",
            "DLC",
            "周期 (ms)",
            "派生作用域 / 差异摘要",
        ])
        _configure_table(self.preview_table)
        self.preview_table.horizontalHeader().setSectionResizeMode(7, QHeaderView.Stretch)
        layout.addWidget(self.preview_table, 1)

        self.edit_dbc_path.textChanged.connect(self._invalidate_preview)
        self.ecu_combo.currentIndexChanged.connect(self._invalidate_preview)
        self.channel_combo.currentIndexChanged.connect(self._invalidate_preview)
        self.chk_update_existing.toggled.connect(self._invalidate_preview)
        self.chk_include_diag.toggled.connect(self._invalidate_preview)
        self.chk_derive_ipdum.toggled.connect(self._invalidate_preview)
        self.rb_dbc.toggled.connect(self._on_source_mode_changed)
        self.rb_extract.toggled.connect(self._on_source_mode_changed)

        self.update_widget = CommUpdateWorkflowWidget(service, self)
        self.update_widget.config_changed.connect(self.config_changed)
        self.sub_tabs.addTab(sync_page, "快速同步派生 (DBC / Extract)")
        self.sub_tabs.addTab(self.update_widget, "增量 Update 审阅 (3-Way Diff)")
        outer_layout.addWidget(self.sub_tabs)

        self.reload()
        self._auto_detect_project_dbc()

    def show_sync_subtab(self) -> None:
        self.sub_tabs.setCurrentIndex(0)

    def show_update_subtab(self) -> None:
        self.sub_tabs.setCurrentIndex(1)

    def _on_source_mode_changed(self) -> None:
        is_extract = self.rb_extract.isChecked()
        self.file_row_label.setText("Extract 目录:" if is_extract else "DBC 文件:")
        self.edit_dbc_path.setPlaceholderText(
            "选择 System Extract 目录（含 System/Communication.arxml...）" if is_extract else "选择 .dbc 文件路径..."
        )
        self.ecu_combo.setEditable(is_extract)
        self.chk_include_diag.setEnabled(not is_extract)
        self.chk_derive_ipdum.setEnabled(not is_extract)
        self.chk_derive_ipdum.setVisible(not is_extract)
        self.ecu_combo.setToolTip(
            "System Extract 模式：选择或输入本机 ECU 短名；PDU 短名带 _Tx/_Rx 时按后缀判断方向，否则在预览中核对"
            if is_extract
            else "本机发送的报文派生为 TX，本机作为信号接收方的报文派生为 RX，其余节点间报文自动跳过"
        )
        self._invalidate_preview()

    def _on_browse_dbc(self) -> None:
        if self.rb_extract.isChecked():
            proj_path = getattr(self.service.project, "path", None)
            start = str(Path(proj_path).parent) if proj_path else str(Path.home())
            dir_path = QFileDialog.getExistingDirectory(self, "选择 System Extract 目录", start)
            if dir_path:
                self.edit_dbc_path.setText(dir_path)
                self._load_dbc_metadata()
            return
        proj_path = getattr(self.service.project, "path", None)
        start = str(Path(proj_path).parent) if proj_path else str(Path.home())
        file_path, _ = QFileDialog.getOpenFileName(
            self, "选择 DBC 通信矩阵文件", start, "DBC Files (*.dbc);;All Files (*)"
        )
        if file_path:
            self.edit_dbc_path.setText(file_path)
            self._load_dbc_metadata()

    def _invalidate_preview(self) -> None:
        had_plan = self._current_plan is not None
        self._current_plan = None
        self.apply_btn.setEnabled(False)
        if had_plan:
            self.preview_table.setRowCount(0)
            self.summary_label.setText("配置选项已变更，请重新点击「预览派生差异」。")

    def reload(self) -> None:
        prev_ch = self.channel_combo.currentData()
        self.channel_combo.blockSignals(True)
        try:
            self.channel_combo.clear()
            self.channel_combo.addItem("(自动选择首个通道)", "")
            for row in self.service.list_channel_rows():
                self.channel_combo.addItem(row.channel_name, row.channel_name)
            idx = self.channel_combo.findData(prev_ch)
            if idx >= 0:
                self.channel_combo.setCurrentIndex(idx)
        finally:
            self.channel_combo.blockSignals(False)
        if hasattr(self, "update_widget"):
            self.update_widget.reload()

    def _auto_detect_project_dbc(self) -> None:
        proj_path = getattr(self.service.project, "path", None)
        if not proj_path:
            return
        root = Path(proj_path).parent
        candidates = sorted(root.glob("DemoDatabase/*.dbc")) + sorted(root.glob("system/**/*.dbc"))
        if candidates and not self.edit_dbc_path.text().strip():
            self.edit_dbc_path.setText(str(candidates[0]))
            self._load_dbc_metadata()

    def _load_dbc_metadata(self) -> None:
        raw = self.edit_dbc_path.text().strip()
        if not raw:
            return
        if self.rb_extract.isChecked():
            self._load_extract_metadata(raw)
            return
        if not Path(raw).is_file():
            return
        try:
            db = DbcParser().parse_database(Path(raw))
        except Exception as exc:
            self._invalidate_preview()
            self.summary_label.setText(f"❌ 无法解析 DBC: {exc}")
            return
        self._invalidate_preview()
        prev = self.ecu_combo.currentText()
        self.ecu_combo.blockSignals(True)
        try:
            self.ecu_combo.clear()
            for node in db.ecu_nodes:
                self.ecu_combo.addItem(node, node)
            if prev:
                idx = self.ecu_combo.findText(prev)
                if idx >= 0:
                    self.ecu_combo.setCurrentIndex(idx)
            elif "MCU" in db.ecu_nodes:
                self.ecu_combo.setCurrentText("MCU")
        finally:
            self.ecu_combo.blockSignals(False)
        self.summary_label.setText(
            f"已加载 DBC：{db.db_name} | 节点: {', '.join(db.ecu_nodes) or '-'} | 共 {len(db.messages)} 条报文"
        )

    def _load_extract_metadata(self, raw: str) -> None:
        """Load System Extract directory: list ECU/Pdu short-names for selection."""
        dir_path = Path(raw)
        if not dir_path.is_dir():
            self._invalidate_preview()
            self.summary_label.setText(f"❌ System Extract 目录不存在: {dir_path}")
            return
        try:
            from ...generator.rte.swc_parser import SwcSystemIndex

            idx = SwcSystemIndex.load_directory(dir_path)
        except Exception as exc:
            self._invalidate_preview()
            self.summary_label.setText(f"❌ 无法解析 System Extract: {exc}")
            return
        if not idx:
            self._invalidate_preview()
            self.summary_label.setText(f"❌ 未在 {dir_path} 下找到可解析的 ARXML")
            return
        self._invalidate_preview()
        prev = self.ecu_combo.currentText().strip()
        self.ecu_combo.blockSignals(True)
        try:
            self.ecu_combo.clear()
            names = sorted(
                set(getattr(idx, "ecu_instances", []) or [])
                | {swc.short_name for swc in idx.swc_types_by_name.values()}
            )
            if not names:
                names = ["ECU"]
            for n in names:
                self.ecu_combo.addItem(n, n)
            if prev:
                idx_found = self.ecu_combo.findText(prev)
                if idx_found >= 0:
                    self.ecu_combo.setCurrentIndex(idx_found)
                else:
                    self.ecu_combo.setEditText(prev)
        finally:
            self.ecu_combo.blockSignals(False)
        frames = idx.ipdu_frames()
        sig_groups = idx.signal_groups()
        grp_info = f" | 信号组 {len(sig_groups)} 个" if sig_groups else ""
        self.summary_label.setText(
            f"已加载 System Extract：{len(idx.source_files)} 个 ARXML | {len(frames)} 个 PDU/帧{grp_info} | "
            f"ECU/SWC {len(idx.ecu_instances) or len(idx.swc_types_by_name)} 个"
        )

    def _on_preview_sync(self) -> None:
        raw = self.edit_dbc_path.text().strip()
        if not raw:
            QMessageBox.warning(self, "预览派生差异", "请先选择输入源（.dbc 文件或 System Extract 目录）。")
            return
        if self.rb_extract.isChecked():
            self._on_preview_extract(raw)
            return
        if not Path(raw).is_file():
            QMessageBox.warning(self, "DBC 预览", "请先选择一个有效的 .dbc 文件。")
            return
        if self.ecu_combo.count() == 0:
            self._load_dbc_metadata()
        ecu_node = self.ecu_combo.currentText().strip()
        if not ecu_node:
            QMessageBox.warning(self, "DBC 预览", "DBC 中未检测到 ECU 节点（BU_）。")
            return
        plan = plan_dbc_sync(
            self.service.project,
            Path(raw),
            ecu_node=ecu_node,
            channel_name=self.channel_combo.currentData() or None,
            include_diag=self.chk_include_diag.isChecked(),
            update_existing=self.chk_update_existing.isChecked(),
            derive_ipdum=self.chk_derive_ipdum.isChecked(),
        )
        self._current_plan = plan
        self._populate_preview(plan)

    def _on_preview_extract(self, raw: str) -> None:
        dir_path = Path(raw)
        if not dir_path.is_dir():
            QMessageBox.warning(self, "System Extract 预览", "请选择有效的 System Extract 目录。")
            return
        if self.ecu_combo.count() == 0:
            self._load_extract_metadata(raw)
        ecu_node = self.ecu_combo.currentText().strip()
        if not ecu_node:
            QMessageBox.warning(self, "System Extract 预览", "未选择本机 ECU 短名。")
            return
        plan = plan_extract_sync(
            self.service.project,
            str(dir_path),
            ecu_short_name=ecu_node,
            update_existing=self.chk_update_existing.isChecked(),
        )
        self._current_plan = plan
        self._populate_extract_preview(plan)

    def _populate_preview(self, plan: DbcSyncPlan) -> None:
        self.preview_table.setRowCount(len(plan.items))
        create_cnt = sum(1 for i in plan.items if i.action == "create")
        update_cnt = sum(1 for i in plan.items if i.action == "update")
        unchanged_cnt = sum(1 for i in plan.items if i.action == "unchanged")
        skip_cnt = sum(1 for i in plan.items if i.action == "skip")

        for idx, item in enumerate(plan.items):
            lbl, col = _SYNC_ACTION_LABELS.get(item.action, (item.action, _MUTED_COLOR))
            items = [
                _ro_item(lbl, color=col, bold=True),
                _ro_item(item.direction),
                _ro_item(item.category),
                _ro_item(item.message_name),
                _ro_item(item.can_id_hex),
                _ro_item(str(item.dlc)),
                _ro_item(f"{item.cycle_time_ms:g}" if item.cycle_time_ms is not None else "-"),
                _ro_item(item.target_summary),
            ]
            for c_idx, it in enumerate(items):
                self.preview_table.setItem(idx, c_idx, it)

        mods_str = ", ".join(plan.target_modules) or "无"
        self.summary_label.setText(
            f"预览完成（节点 {plan.ecu_node} → 目标模块 [{mods_str}]）："
            f"新建 {create_cnt}，更新 {update_cnt}，未变化 {unchanged_cnt}，跳过 {skip_cnt}"
        )
        self.apply_btn.setEnabled(create_cnt + update_cnt > 0)

    def _populate_extract_preview(self, plan: ExtractSyncPlan) -> None:
        grp_rows = list(getattr(plan, "signal_groups", []) or [])
        self.preview_table.setRowCount(len(plan.items) + len(grp_rows))
        create_cnt = sum(1 for i in plan.items if i.action == "create")
        update_cnt = sum(1 for i in plan.items if i.action == "update")
        unchanged_cnt = sum(1 for i in plan.items if i.action == "unchanged")

        for idx, item in enumerate(plan.items):
            lbl, col = _SYNC_ACTION_LABELS.get(item.action, (item.action, _MUTED_COLOR))
            items = [
                _ro_item(lbl, color=col, bold=True),
                _ro_item(item.direction),
                _ro_item("COM"),
                _ro_item(item.pdu_short_name),
                _ro_item(item.can_id_hex or "-"),
                _ro_item(str(item.dlc)),
                _ro_item("-"),
                _ro_item(item.target_summary),
            ]
            for c_idx, it in enumerate(items):
                self.preview_table.setItem(idx, c_idx, it)

        grp_actionable = 0
        base_idx = len(plan.items)
        for offset, grp in enumerate(grp_rows):
            act = grp.action
            if act in ("create", "update"):
                grp_actionable += 1
            lbl, col = _SYNC_ACTION_LABELS.get(act, (act, _MUTED_COLOR))
            assign_cnt = sum(1 for a in grp.actions if a == "assign")
            items = [
                _ro_item(lbl, color=col, bold=True),
                _ro_item("-"),
                _ro_item("SIG_GRP"),
                _ro_item(grp.group_name),
                _ro_item("-"),
                _ro_item("-"),
                _ro_item("-"),
                _ro_item(
                    f"信号组 ({grp.ipdu_name or '-'}): "
                    + (
                        f"{assign_cnt}/{len(grp.member_signals)} 成员待绑定"
                        if assign_cnt
                        else f"{len(grp.member_signals)} 成员已同步"
                    )
                ),
            ]
            for c_idx, it in enumerate(items):
                self.preview_table.setItem(base_idx + offset, c_idx, it)

        extra = ""
        if grp_rows:
            extra += f" | 信号组 {len(grp_rows)} ({grp_actionable} 待变更)"
        if plan.unmapped_signals:
            extra += f" | {len(plan.unmapped_signals)} 个未映射 SystemSignal"
        self.summary_label.setText(
            f"System Extract 预览（节点 {plan.ecu_short_name}）："
            f"新建 {create_cnt}，更新 {update_cnt}，未变化 {unchanged_cnt}{extra}"
        )
        self.apply_btn.setEnabled(create_cnt + update_cnt + grp_actionable > 0)

    def _on_apply_sync(self) -> None:
        if self._current_plan is None:
            return
        if isinstance(self._current_plan, ExtractSyncPlan):
            res = apply_extract_sync(self.service.project, self._current_plan)
            if res.skipped_locked:
                QMessageBox.warning(
                    self,
                    "部分项受 Pre 锁跳过",
                    "\n".join(res.skipped_locked[:5]),
                )
            total_changed = (
                res.created_ecuc_pdus
                + res.created_canif_pdus
                + res.updated_canif_pdus
                + res.created_pdur_paths
                + res.created_com_ipdus
                + res.updated_com_ipdus
                + res.created_com_signals
                + res.updated_com_signals
                + res.created_signal_groups
                + res.assigned_group_signals
            )
            if total_changed > 0:
                self.config_changed.emit()
            self._on_preview_sync()
            grp_msg = (
                f"\nComSignalGroup: +{res.created_signal_groups} / 绑定成员 +{res.assigned_group_signals}"
                if (res.created_signal_groups or res.assigned_group_signals)
                else ""
            )
            QMessageBox.information(
                self,
                "System Extract 派生完成",
                f"新建 EcuC PDU: {res.created_ecuc_pdus}\n"
                f"CanIf PDU: +{res.created_canif_pdus} / 更新 {res.updated_canif_pdus}\n"
                f"PduR 路由: +{res.created_pdur_paths}\n"
                f"ComIPdu: +{res.created_com_ipdus} / 更新 {res.updated_com_ipdus}\n"
                f"ComSignal: +{res.created_com_signals} / 更新 {res.updated_com_signals}"
                f"{grp_msg}",
            )
            return
        res = apply_dbc_sync(self.service.project, self._current_plan)
        if res.skipped_locked:
            QMessageBox.warning(
                self,
                "部分项受 Pre 锁跳过",
                "\n".join(res.skipped_locked[:5]),
            )
        total_changed = (
            res.created_ecuc_pdus
            + res.created_canif_pdus
            + res.updated_canif_pdus
            + res.created_pdur_paths
            + res.created_com_ipdus
            + res.updated_com_ipdus
            + res.created_com_signals
            + res.updated_com_signals
            + res.created_ipdum_pathways
        )
        if total_changed > 0:
            self.config_changed.emit()
        self._on_preview_sync()
        ipdum_msg = f"\nIpduM 通道: +{res.created_ipdum_pathways}" if res.created_ipdum_pathways else ""
        QMessageBox.information(
            self,
            "DBC 派生完成",
            f"新建 EcuC PDU: {res.created_ecuc_pdus}\n"
            f"CanIf PDU: +{res.created_canif_pdus} / 更新 {res.updated_canif_pdus}\n"
            f"PduR 路由: +{res.created_pdur_paths}\n"
            f"ComIPdu: +{res.created_com_ipdus} / 更新 {res.updated_com_ipdus}\n"
            f"ComSignal: +{res.created_com_signals} / 更新 {res.updated_com_signals}"
            f"{ipdum_msg}",
        )


# ----------------------------------------------------------------------
# Tab 6: Com Signal Groups & E2E
# ----------------------------------------------------------------------

class ComSignalGroupTab(QWidget):
    """ComSignalGroup / ComIPduGroup management with E2E Profile binding."""

    config_changed = Signal()
    navigate_requested = Signal(str)

    def __init__(self, service: CommunicationWorkbenchService, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.service = service
        self._loading = False

        layout = QVBoxLayout(self)

        hint = QLabel(
            "ComSignalGroup 将同一报文的多个信号捆绑为原子收发组（E2E CRC/Counter 场景常用）；"
            "ComIPduGroup 将多个报文归组供 BswM 启停联动。组内信号经 ComSignalRefs 多引用挂载。"
        )
        hint.setStyleSheet("color: #57606a;")
        hint.setWordWrap(True)
        layout.addWidget(hint)

        # Toolbar
        bar = QHBoxLayout()
        bar.addWidget(QLabel("新建信号组:"))
        self.edit_group_name = QLineEdit()
        self.edit_group_name.setPlaceholderText("组短名（如 MCU_Status_Tx_Group）")
        self.edit_group_name.setMaximumWidth(260)
        bar.addWidget(self.edit_group_name)

        self.combo_ipdu = QComboBox()
        self.combo_ipdu.setMinimumWidth(180)
        bar.addWidget(self.combo_ipdu)

        self.create_btn = QPushButton("新建信号组")
        self.create_btn.clicked.connect(self._on_create_group)
        bar.addWidget(self.create_btn)
        bar.addStretch()
        layout.addLayout(bar)

        vsplit = QSplitter(Qt.Horizontal)

        # Left: group table
        left_box = QGroupBox("信号组 / IPdu 组")
        ll = QVBoxLayout(left_box)
        self.group_table = QTableWidget(0, 5)
        self.group_table.setHorizontalHeaderLabels(["组名", "类型", "方向", "成员", "E2E"])
        _configure_table(self.group_table)
        self.group_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        self.group_table.itemSelectionChanged.connect(self._on_group_selected)
        ll.addWidget(self.group_table)

        grp_btns = QHBoxLayout()
        self.locate_grp_btn = QPushButton("在基础编辑器中定位")
        self.locate_grp_btn.setEnabled(False)
        self.locate_grp_btn.clicked.connect(self._on_locate_group)
        grp_btns.addWidget(self.locate_grp_btn)

        self.delete_grp_btn = QPushButton("删除选中组")
        self.delete_grp_btn.setEnabled(False)
        self.delete_grp_btn.clicked.connect(self._on_delete_group)
        grp_btns.addWidget(self.delete_grp_btn)
        grp_btns.addStretch()
        ll.addLayout(grp_btns)
        vsplit.addWidget(left_box)

        # Right: member editor
        right_box = QGroupBox("组成员 / E2E 绑定")
        rl = QVBoxLayout(right_box)

        mem_row = QHBoxLayout()
        mem_row.addWidget(QLabel("组内信号:"))
        self.member_table = QTableWidget(0, 2)
        self.member_table.setHorizontalHeaderLabels(["信号名", "状态"])
        _configure_table(self.member_table)
        self.member_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        rl.addWidget(self.member_table, 1)

        sig_row = QHBoxLayout()
        sig_row.addWidget(QLabel("可用信号:"))
        self.signal_combo = QComboBox()
        self.signal_combo.setMinimumWidth(200)
        sig_row.addWidget(self.signal_combo, 1)

        self.assign_btn = QPushButton("分配 →")
        self.assign_btn.setEnabled(False)
        self.assign_btn.clicked.connect(self._on_assign)
        sig_row.addWidget(self.assign_btn)

        self.remove_btn = QPushButton("← 移除")
        self.remove_btn.setEnabled(False)
        self.remove_btn.clicked.connect(self._on_remove)
        sig_row.addWidget(self.remove_btn)
        rl.addLayout(sig_row)

        e2e_row = QHBoxLayout()
        e2e_row.addWidget(QLabel("E2E Profile:"))
        self.e2e_combo = QComboBox()
        self.e2e_combo.setMinimumWidth(220)
        self.e2e_combo.setToolTip("将选中信号组绑定到 E2E Profile（写 ComE2EMsgRef / ComSignalGroupE2ERef）")
        e2e_row.addWidget(self.e2e_combo, 1)
        self.bind_e2e_btn = QPushButton("绑定 E2E")
        self.bind_e2e_btn.setEnabled(False)
        self.bind_e2e_btn.clicked.connect(self._on_bind_e2e)
        e2e_row.addWidget(self.bind_e2e_btn)
        rl.addLayout(e2e_row)

        vsplit.addWidget(right_box)
        layout.addWidget(vsplit, 1)

        self._selected_group: Optional[str] = None
        self._selected_kind: Optional[str] = None
        self._selected_container_path: str = ""
        self._group_row_meta: List[Tuple[str, Any]] = []
        self.reload()

    # -- reload / selection -------------------------------------------------

    def reload(self) -> None:
        prev_kind = self._selected_kind
        prev = self._selected_group
        self._selected_group = None
        self._selected_kind = None
        self._selected_container_path = ""

        # IPdu combo
        self.combo_ipdu.blockSignals(True)
        self.combo_ipdu.clear()
        self.combo_ipdu.addItem("(不绑定 IPdu)", "")
        for ipdu in self.service.list_message_rows():
            if ipdu.com_ipdu_name:
                self.combo_ipdu.addItem(ipdu.com_ipdu_name, ipdu.com_ipdu_name)
        self.combo_ipdu.blockSignals(False)

        # Available signals combo (all ComSignals)
        self._reload_signal_combo()

        # E2E profile choices
        self.e2e_combo.blockSignals(True)
        self.e2e_combo.clear()
        for prof in self.service._e2e_profile_choices():
            self.e2e_combo.addItem(prof, prof)
        self.e2e_combo.blockSignals(False)

        self._populate_groups()
        if prev and self._selected_group is None:
            # re-select the previously selected group if it still exists
            for r, (k, g_obj) in enumerate(self._group_row_meta):
                if g_obj.group_name == prev and (prev_kind is None or k == prev_kind):
                    self.group_table.selectRow(r)
                    # selectRow may be a no-op when the row selection was preserved by setRowCount;
                    # force a refresh so members/signal-combo repopulate for the restored group.
                    self._on_group_selected()
                    break

    def _reload_signal_combo(self) -> None:
        """Populate the available-signal combo with every ComSignal short-name (or those not grouped)."""
        prev = self.signal_combo.currentData()
        self.signal_combo.blockSignals(True)
        self.signal_combo.clear()
        grouped = set()
        if self._selected_kind == "signal_group" and self._selected_group:
            for g in self.service.list_signal_group_rows():
                if g.group_name == self._selected_group:
                    grouped.update(g.member_signals)
        for sig in self.service.list_signal_rows():
            if sig.signal_name in grouped:
                continue
            self.signal_combo.addItem(sig.signal_name, sig.signal_name)
        self.signal_combo.blockSignals(False)
        if prev:
            idx = self.signal_combo.findData(prev)
            if idx >= 0:
                self.signal_combo.setCurrentIndex(idx)

    def _populate_groups(self) -> None:
        sig_rows = self.service.list_signal_group_rows()
        ipdu_rows = self.service.list_ipdu_group_rows()
        total = len(sig_rows) + len(ipdu_rows)
        self._group_row_meta = []
        self.group_table.setRowCount(total)
        for idx, g in enumerate(sig_rows):
            self._group_row_meta.append(("signal_group", g))
            self.group_table.setItem(idx, 0, _ro_item(g.group_name))
            self.group_table.setItem(idx, 1, _ro_item("信号组"))
            self.group_table.setItem(idx, 2, _ro_item(g.direction))
            self.group_table.setItem(idx, 3, _ro_item(f"{len(g.member_signals)}"))
            self.group_table.setItem(idx, 4, _ro_item(g.e2e_profile_ref or "-"))
            if g.has_broken_member:
                self.group_table.item(idx, 0).setForeground(QBrush(_ERROR_COLOR))
        for j, g in enumerate(ipdu_rows, start=len(sig_rows)):
            self._group_row_meta.append(("ipdu_group", g))
            self.group_table.setItem(j, 0, _ro_item(g.group_name))
            self.group_table.setItem(j, 1, _ro_item("IPdu 组"))
            self.group_table.setItem(j, 2, _ro_item(g.direction))
            self.group_table.setItem(j, 3, _ro_item(f"{len(g.member_ipdus)}"))
            self.group_table.setItem(j, 4, _ro_item("-"))
            if g.has_broken_member:
                self.group_table.item(j, 0).setForeground(QBrush(_ERROR_COLOR))
        self._populate_members()

    def _on_group_selected(self) -> None:
        row = self.group_table.currentRow()
        if row < 0 or row >= len(self._group_row_meta):
            self._selected_group = None
            self._selected_kind = None
            self._selected_container_path = ""
            self.member_table.setRowCount(0)
            self.locate_grp_btn.setEnabled(False)
            self.delete_grp_btn.setEnabled(False)
            self.assign_btn.setEnabled(False)
            self.remove_btn.setEnabled(False)
            self.bind_e2e_btn.setEnabled(False)
            self.signal_combo.setEnabled(False)
            self.e2e_combo.setEnabled(False)
            return
        kind, g_obj = self._group_row_meta[row]
        self._selected_kind = kind
        self._selected_group = g_obj.group_name
        self._selected_container_path = getattr(g_obj, "container_path", "") or ""
        is_sig = kind == "signal_group"
        self.locate_grp_btn.setEnabled(bool(self._selected_group))
        self.delete_grp_btn.setEnabled(is_sig)
        self.assign_btn.setEnabled(is_sig)
        self.remove_btn.setEnabled(is_sig)
        self.bind_e2e_btn.setEnabled(is_sig)
        self.signal_combo.setEnabled(is_sig)
        self.e2e_combo.setEnabled(is_sig)
        self._reload_signal_combo()
        self._populate_members()

    def _populate_members(self) -> None:
        if not self._selected_group or not self._selected_kind:
            self.member_table.setRowCount(0)
            return
        com_cfg = self.service._cfg("Com")
        if self._selected_kind == "signal_group":
            self.member_table.setHorizontalHeaderLabels(["信号名", "状态"])
            known_sigs = {c.short_name for c in _iter_containers_by_def(com_cfg, "ComSignal")}
            for g in self.service.list_signal_group_rows():
                if g.group_name == self._selected_group:
                    self.member_table.setRowCount(len(g.member_signals))
                    for i, m in enumerate(g.member_signals):
                        self.member_table.setItem(i, 0, _ro_item(m))
                        ok = (not g.has_broken_member) or (m in known_sigs)
                        self.member_table.setItem(
                            i,
                            1,
                            _ro_item("✓ 组内" if ok else "❌ 缺失", color=None if ok else _ERROR_COLOR),
                        )
                    return
        elif self._selected_kind == "ipdu_group":
            self.member_table.setHorizontalHeaderLabels(["ComIPdu 成员", "状态"])
            known_ipdus = {c.short_name for c in _iter_containers_by_def(com_cfg, "ComIPdu")}
            for g in self.service.list_ipdu_group_rows():
                if g.group_name == self._selected_group:
                    self.member_table.setRowCount(len(g.member_ipdus))
                    for i, m in enumerate(g.member_ipdus):
                        self.member_table.setItem(i, 0, _ro_item(m))
                        ok = m in known_ipdus
                        self.member_table.setItem(
                            i,
                            1,
                            _ro_item("✓ IPdu 组内" if ok else "❌ 缺失", color=None if ok else _ERROR_COLOR),
                        )
                    return
        self.member_table.setRowCount(0)

    # -- actions ------------------------------------------------------------

    def _on_create_group(self) -> None:
        name = self.edit_group_name.text().strip()
        if not name:
            QMessageBox.warning(self, "新建信号组", "请输入组短名。")
            return
        ipdu_name = self.combo_ipdu.currentData() or ""
        try:
            self.service.create_signal_group(name, ipdu_name=ipdu_name)
        except PreLockedError as exc:
            QMessageBox.warning(self, "受 Pre 锁限制", str(exc))
            return
        except ValueError as exc:
            QMessageBox.warning(self, "新建信号组", str(exc))
            return
        self.edit_group_name.clear()
        self.config_changed.emit()
        self.reload()

    def _on_assign(self) -> None:
        sig_name = self.signal_combo.currentData()
        if self._selected_kind != "signal_group" or not sig_name or not self._selected_group:
            return
        try:
            self.service.assign_signal_to_group(self._selected_group, sig_name)
        except PreLockedError as exc:
            QMessageBox.warning(self, "受 Pre 锁限制", str(exc))
            return
        except ValueError as exc:
            QMessageBox.warning(self, "分配信号", str(exc))
            return
        self.config_changed.emit()
        self.reload()

    def _on_remove(self) -> None:
        if self._selected_kind != "signal_group" or not self._selected_group:
            return
        mem_row = self.member_table.currentRow()
        if mem_row < 0:
            QMessageBox.information(self, "移除信号", "请先在组内信号列表选择要移除的信号。")
            return
        item = self.member_table.item(mem_row, 0)
        if item is None:
            return
        try:
            removed = self.service.remove_signal_from_group(self._selected_group, item.text())
        except PreLockedError as exc:
            QMessageBox.warning(self, "受 Pre 锁限制", str(exc))
            return
        if removed:
            self.config_changed.emit()
        self.reload()

    def _on_delete_group(self) -> None:
        if self._selected_kind != "signal_group" or not self._selected_group:
            return
        try:
            deleted = self.service.delete_signal_group(self._selected_group)
        except PreLockedError as exc:
            QMessageBox.warning(self, "受 Pre 锁限制", str(exc))
            return
        if deleted:
            self.config_changed.emit()
        self.reload()

    def _on_bind_e2e(self) -> None:
        if self._selected_kind != "signal_group" or not self._selected_group:
            return
        prof = self.e2e_combo.currentData()
        if not prof:
            QMessageBox.information(self, "绑定 E2E", "未检测到可用的 E2E Profile。")
            return
        try:
            self.service.set_signal_group_e2e(self._selected_group, prof)
        except PreLockedError as exc:
            QMessageBox.warning(self, "受 Pre 锁限制", str(exc))
            return
        except ValueError as exc:
            QMessageBox.warning(self, "绑定 E2E", str(exc))
            return
        self.config_changed.emit()
        self.reload()

    def _on_locate_group(self) -> None:
        if self._selected_group:
            self.navigate_requested.emit(
                self._selected_container_path or f"/Com/ComConfig/{self._selected_group}"
            )


# ----------------------------------------------------------------------
# Tab 7: Can Mailbox & Filter
# ----------------------------------------------------------------------

_MAILBOX_KIND_LABELS: Dict[str, str] = {
    "CAN_HARDWARE_OBJECT_RX": "RX 邮箱 (HardwareObject)",
    "CAN_HARDWARE_OBJECT_TX": "TX 邮箱 (HardwareObject)",
    "CAN_HW_FILTER": "硬件滤波器 (CanHwFilter)",
    "CAN_MAINFUNCTION_PERIOD_REF": "轮询周期引用 (RWPeriodRef)",
}


class CanMailboxTab(QWidget):
    """Preview and generate/repair Can mailbox, filter, and polling configuration."""

    config_changed = Signal()
    navigate_requested = Signal(str)

    def __init__(self, service: CommunicationWorkbenchService, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.service = service
        self._current_plan: Optional[CanMailboxSyncPlan] = None
        self._all_entries: List[Dict[str, Any]] = []
        self._row_entries: List[Dict[str, Any]] = []
        self._filter_update_count: int = 0
        self._last_plan_warnings: List[str] = []

        layout = QVBoxLayout(self)

        hint = QLabel(
            "从 CanIfHrhCfg / CanIfHthCfg 沿 CanIfCtrlCanCtrlRef 解析到 Can 控制器，"
            "自动派生缺失的 CanHardwareObject（RX/TX 邮箱）、CanHwFilter（滤波器 code/mask）、"
            "轮询模式所需的 CanMainFunctionRWPeriodRef，并检测已有滤波器是否覆盖全部绑定的 RX CAN ID。"
        )
        hint.setStyleSheet("color: #57606a;")
        hint.setWordWrap(True)
        layout.addWidget(hint)

        btn_row = QHBoxLayout()
        self.preview_btn = QPushButton("检查邮箱与滤波器")
        self.preview_btn.clicked.connect(self._on_preview)
        btn_row.addWidget(self.preview_btn)

        self.apply_btn = QPushButton("生成缺失配置 / 修复滤波器")
        self.apply_btn.setEnabled(False)
        self.apply_btn.clicked.connect(self._on_apply)
        btn_row.addWidget(self.apply_btn)

        self.locate_btn = QPushButton("在基础编辑器中定位")
        self.locate_btn.setEnabled(False)
        self.locate_btn.clicked.connect(self._on_locate)
        btn_row.addWidget(self.locate_btn)

        self.only_issues_check = QCheckBox("仅显示缺失/异常")
        self.only_issues_check.setChecked(True)
        self.only_issues_check.setToolTip("默认只显示需新建或滤波器覆盖不全的条目；取消勾选可展开查看已存在且正常的条目")
        self.only_issues_check.toggled.connect(self._render_preview_table)
        btn_row.addWidget(self.only_issues_check)

        btn_row.addStretch()
        layout.addLayout(btn_row)

        self.summary_label = QLabel("")
        self.summary_label.setStyleSheet("color: #57606a;")
        self.summary_label.setWordWrap(True)
        layout.addWidget(self.summary_label)

        self.preview_table = QTableWidget(0, 6)
        self.preview_table.setHorizontalHeaderLabels([
            "状态",
            "对象",
            "控制器",
            "关联 CanIf 句柄",
            "CAN ID",
            "检查说明 / 派生摘要",
        ])
        _configure_table(self.preview_table)
        self.preview_table.horizontalHeader().setSectionResizeMode(5, QHeaderView.Stretch)
        self.preview_table.itemSelectionChanged.connect(self._on_row_selected)
        layout.addWidget(self.preview_table, 1)

        self.reload()

    def reload(self) -> None:
        if self.service._cfg("Can") is None or self.service._cfg("CanIf") is None:
            self.preview_btn.setEnabled(False)
            self.apply_btn.setEnabled(False)
            self.locate_btn.setEnabled(False)
            self._current_plan = None
            self._all_entries = []
            self._row_entries = []
            self._filter_update_count = 0
            self._last_plan_warnings = []
            self.preview_table.setRowCount(0)
            self.summary_label.setStyleSheet("color: #57606a;")
            self.summary_label.setText("未加载 Can / CanIf 模块，无法派生邮箱与滤波器。")
            return
        self.preview_btn.setEnabled(True)
        self._on_preview()

    def _on_preview(self) -> None:
        plan = plan_can_mailbox_sync(self.service.project)
        flt_diags = collect_can_filter_coverage_diagnostics(self.service)
        self._current_plan = plan
        self._last_plan_warnings = list(plan.warnings)

        entries: List[Dict[str, Any]] = []
        matched_diag_paths = set()

        for item in plan.items:
            action = item.action
            summary = item.target_summary
            if item.kind == "CAN_HW_FILTER" and action == "unchanged":
                item_path = (item.container_path or "").rstrip("/")
                matched_diag = None
                for d in flt_diags:
                    diag_path = d.container_path.rstrip("/")
                    if (
                        item_path == diag_path
                        or item_path.startswith(diag_path + "/")
                        or (item.hoh_name and diag_path.rsplit("/", 1)[-1] == item.hoh_name)
                    ):
                        matched_diag = d
                        break
                if matched_diag is not None:
                    matched_diag_paths.add(matched_diag.container_path.rstrip("/"))
                    action = "update"
                    summary = (
                        f"{matched_diag.message}（{matched_diag.suggested_fix}）"
                        if matched_diag.suggested_fix
                        else matched_diag.message
                    )

            entries.append(
                {
                    "action": action,
                    "kind": item.kind,
                    "controller_name": item.controller_name,
                    "handle_name": item.handle_name,
                    "can_id_hex": item.can_id_hex or "-",
                    "summary": summary,
                    "container_path": item.container_path,
                }
            )

        for d in flt_diags:
            diag_path = d.container_path.rstrip("/")
            if diag_path in matched_diag_paths:
                continue
            entries.append(
                {
                    "action": "update",
                    "kind": "CAN_HW_FILTER",
                    "controller_name": "-",
                    "handle_name": diag_path.rsplit("/", 1)[-1] or "-",
                    "can_id_hex": "-",
                    "summary": f"{d.message}（{d.suggested_fix}）" if d.suggested_fix else d.message,
                    "container_path": d.container_path,
                }
            )

        self._all_entries = entries
        self._filter_update_count = sum(1 for e in entries if e["action"] == "update")
        self._render_preview_table()

    def _render_preview_table(self) -> None:
        create_cnt = sum(1 for e in self._all_entries if e["action"] == "create")
        update_cnt = sum(1 for e in self._all_entries if e["action"] == "update")
        ok_cnt = len(self._all_entries) - create_cnt - update_cnt

        only_issues = self.only_issues_check.isChecked()
        visible = (
            [e for e in self._all_entries if e["action"] != "unchanged"]
            if only_issues
            else list(self._all_entries)
        )

        self._row_entries = visible
        self.preview_table.setRowCount(len(visible))
        self.locate_btn.setEnabled(False)

        for idx, entry in enumerate(visible):
            action = entry["action"]
            if action == "create":
                status_lbl, status_col, is_bold = "需新建", _ERROR_COLOR, True
            elif action == "update":
                if entry["kind"] == "CAN_HW_FILTER":
                    status_lbl, status_col, is_bold = "需更新 (滤波未覆盖)", _WARN_COLOR, True
                else:
                    status_lbl, status_col, is_bold = "需更新 (补全缺失参数)", _WARN_COLOR, True
            else:
                status_lbl, status_col, is_bold = "已存在 (正常)", _MUTED_COLOR, False

            kind_lbl = _MAILBOX_KIND_LABELS.get(
                entry["kind"],
                str(entry["kind"]).replace("CAN_", "").replace("_", " "),
            )
            self.preview_table.setItem(idx, 0, _ro_item(status_lbl, color=status_col, bold=is_bold))
            self.preview_table.setItem(idx, 1, _ro_item(kind_lbl))
            self.preview_table.setItem(idx, 2, _ro_item(entry["controller_name"]))
            self.preview_table.setItem(idx, 3, _ro_item(entry["handle_name"]))
            self.preview_table.setItem(idx, 4, _ro_item(entry["can_id_hex"]))
            self.preview_table.setItem(idx, 5, _ro_item(entry["summary"]))

        warn_txt = ("；".join(self._last_plan_warnings)) if self._last_plan_warnings else ""
        if (create_cnt + update_cnt) > 0:
            msg = (
                f"检查完成：待新建 {create_cnt} 项，待更新滤波器 {update_cnt} 项，"
                f"已存在正常项 {ok_cnt} 项。"
            )
            if only_issues and ok_cnt > 0:
                msg += "（当前仅显示待处理项，取消勾选「仅显示缺失/异常」可查看全部）"
            if warn_txt:
                msg += f" {warn_txt}"
            self.summary_label.setStyleSheet("color: #57606a;")
            self.summary_label.setText(msg)
        else:
            msg = (
                f"检查完成：本页签无缺失或异常（待新建 0 项，待更新 0 项，已存在正常项 {ok_cnt} 项）。"
            )
            if only_issues and ok_cnt > 0:
                msg += "取消勾选「仅显示缺失/异常」可展开查看已存在明细；若顶部仍有告警说明位于其他页签，请点顶部「去查看」或「一键修复」。"
            if warn_txt:
                msg += f" {warn_txt}"
            self.summary_label.setStyleSheet("color: #1b7f37;")
            self.summary_label.setText(msg)

        self.apply_btn.setEnabled((create_cnt + update_cnt) > 0)

    def _on_row_selected(self) -> None:
        row = self.preview_table.currentRow()
        if 0 <= row < len(self._row_entries):
            self.locate_btn.setEnabled(True)
        else:
            self.locate_btn.setEnabled(False)

    def _on_apply(self) -> None:
        if self._current_plan is None and self._filter_update_count == 0:
            return

        created_hoh = 0
        created_flt = 0
        created_periods = 0
        set_refs = 0
        updated_flt = 0
        backfilled = 0
        skipped_locked: List[str] = []
        failed: List[str] = []

        if self._current_plan is not None and any(
            i.action in ("create", "update") for i in self._current_plan.items
        ):
            res = apply_can_mailbox_sync(self.service.project, self._current_plan)
            created_hoh = res.created_hardware_objects
            created_flt = res.created_hw_filters
            created_periods = res.created_main_function_periods
            set_refs = res.set_polling_period_refs
            backfilled = getattr(res, "backfilled_hardware_objects", 0)
            skipped_locked.extend(res.skipped_locked)

        if self._filter_update_count > 0:
            solve_plan = self.service.plan_comm_solving()
            flt_ids = [a.action_id for a in solve_plan.actions if a.code == "CAN_FILTER_NOT_COVERED"]
            if flt_ids:
                solve_res = self.service.apply_comm_solving(solve_plan, selected_action_ids=flt_ids)
                updated_flt = solve_res.applied_count
                skipped_locked.extend(solve_res.skipped_locked)
                failed.extend(solve_res.failed)

        if skipped_locked:
            QMessageBox.warning(self, "部分项受 Pre 锁跳过", "\n".join(skipped_locked[:5]))
        if failed:
            QMessageBox.warning(self, "部分滤波器修复失败", "\n".join(failed[:5]))

        total = created_hoh + created_flt + created_periods + set_refs + updated_flt + backfilled
        if total > 0:
            self.config_changed.emit()
        self._on_preview()
        QMessageBox.information(
            self,
            "Can 邮箱与滤波器处理完成",
            f"新建 CanHardwareObject: {created_hoh}\n"
            f"新建 CanHwFilter: {created_flt}\n"
            f"新建 Poll 周期/引用: {created_periods} / {set_refs}\n"
            f"更新扩展 CanHwFilter 覆盖范围: {updated_flt}\n"
            f"补全缺失参数: {backfilled}",
        )

    def _on_locate(self) -> None:
        row = self.preview_table.currentRow()
        if row < 0 or row >= len(self._row_entries):
            return
        entry = self._row_entries[row]
        path = entry.get("container_path") or "/Can"
        self.navigate_requested.emit(path)
