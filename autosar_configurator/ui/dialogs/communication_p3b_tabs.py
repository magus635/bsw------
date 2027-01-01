"""Priority 3-B Communication Workbench tabs: CanNm/ComM PNC, IpduM, and SecOC."""

from typing import Dict, List, Optional, Sequence, Tuple

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QBrush, QColor, QFont
from PySide6.QtWidgets import (
    QAbstractItemView,
    QCheckBox,
    QComboBox,
    QDoubleSpinBox,
    QGridLayout,
    QGroupBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QMessageBox,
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
    CanNmPncInfo,
    ComMPncRow,
    CommunicationWorkbenchService,
    IpduMPathwayRow,
    SecOCPduRow,
    bit_coord_to_pnc_id,
)
from ...core.communication.bit_layout import compute_signal_bits
from ...core.config_manager import PreLockedError

_OK_COLOR = QColor("#1b7f37")
_WARN_COLOR = QColor("#a65e00")
_ERROR_COLOR = QColor("#b00020")
_MUTED_COLOR = QColor("#57606a")
_SEL_BG = QColor("#fff3cd")
_STATIC_BG = QColor("#d1e7dd")
_DYN_PALETTE = [
    QColor("#cfe2ff"),
    QColor("#e2d9f3"),
    QColor("#f8d7da"),
    QColor("#d2f4ea"),
    QColor("#ffe5d0"),
    QColor("#e7f1ff"),
]
_MASK_ACTIVE_BG = QColor("#d1e7dd")
_MASK_WARN_BG = QColor("#fff3cd")


def _ro_item(
    text: str,
    *,
    color: Optional[QColor] = None,
    bg: Optional[QColor] = None,
    bold: bool = False,
) -> QTableWidgetItem:
    item = QTableWidgetItem(text)
    item.setFlags(item.flags() & ~Qt.ItemIsEditable)
    if color is not None:
        item.setForeground(QBrush(color))
    if bg is not None:
        item.setBackground(QBrush(bg))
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


def _populate_combo(combo: QComboBox, options: Sequence[Tuple[str, str]], *, keep_text: str = "") -> None:
    cur = keep_text or (combo.currentData() or combo.currentText().strip())
    combo.blockSignals(True)
    combo.clear()
    combo.addItem("", "")
    for label, ref_path in options:
        combo.addItem(label, ref_path)
    combo.blockSignals(False)
    _set_editable_combo(combo, str(cur))


def _parse_segments_text(raw: str) -> List[Tuple[int, int]]:
    """Parse ``'pos:len, pos:len'`` text into ``[(pos, len), ...]``."""
    text = (raw or "").strip()
    if not text:
        return []
    out: List[Tuple[int, int]] = []
    for chunk in text.replace(";", ",").split(","):
        part = chunk.strip()
        if not part:
            continue
        if ":" not in part:
            raise ValueError(f"分段格式错误 '{part}'，应为 bitPos:bitLen（如 8:16）")
        p_str, l_str = part.split(":", 1)
        pos = int(p_str.strip())
        length = int(l_str.strip())
        if pos < 0 or length <= 0:
            raise ValueError(f"分段位范围无效: pos={pos}, len={length}")
        out.append((pos, length))
    return out


def _format_segments_text(segments: Sequence[Tuple[int, int]]) -> str:
    return ", ".join(f"{pos}:{length}" for pos, length in segments)


def _parse_csv(raw: str) -> List[str]:
    return [tok.strip() for tok in (raw or "").replace(";", ",").split(",") if tok.strip()]


# ----------------------------------------------------------------------
# Tab 8 Sub-tab 2: CanNm / ComM PNC Bit-Vector Matrix
# ----------------------------------------------------------------------


class CanNmPncWidget(QWidget):
    """Sub-tab inside CanNmTab managing ``CanNmPnInfo``, FilterMask bytes, and ``ComMPnc``."""

    changed = Signal()
    locate_requested = Signal(str, str)  # (module_name, container_path)

    def __init__(self, service: CommunicationWorkbenchService, parent: Optional[QWidget] = None):
        super().__init__(parent)
        self.service = service
        self._pnc_info: Optional[CanNmPncInfo] = None
        self._all_rows: List[ComMPncRow] = []
        self._visible_rows: List[ComMPncRow] = []
        self._updating_matrix = False
        self._setup_ui()

    def _setup_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(6, 6, 6, 6)
        layout.setSpacing(6)

        self.empty_label = QLabel("当前工程未加载 CanNm / ComM 模块，暂无 PNC 局部网络配置可显示。")
        self.empty_label.setStyleSheet("color: #666; font-style: italic; padding: 8px;")
        layout.addWidget(self.empty_label)

        # Global PNC / CanNmPnInfo bar
        self.global_box = QGroupBox("PNC 全局向量与过滤掩码参数 (CanNmPnInfo & ComMGeneral)")
        gg = QGridLayout(self.global_box)
        gg.setContentsMargins(8, 8, 8, 8)
        gg.setHorizontalSpacing(10)
        gg.setVerticalSpacing(6)

        self.chk_pn_eira = QCheckBox("CanNmPnEiraCalcEnabled")
        gg.addWidget(self.chk_pn_eira, 0, 0)

        gg.addWidget(QLabel("PnResetTime(ms):"), 0, 1)
        self.spin_pn_reset_ms = QDoubleSpinBox()
        self.spin_pn_reset_ms.setRange(0.0, 600000.0)
        self.spin_pn_reset_ms.setDecimals(2)
        self.spin_pn_reset_ms.setValue(1000.0)
        gg.addWidget(self.spin_pn_reset_ms, 0, 2)

        gg.addWidget(QLabel("EiraRxNSduRef:"), 0, 3)
        self.combo_eira_pdu = QComboBox()
        self.combo_eira_pdu.setEditable(True)
        gg.addWidget(self.combo_eira_pdu, 0, 4)

        gg.addWidget(QLabel("Offset (Byte):"), 0, 5)
        self.spin_pn_offset = QSpinBox()
        self.spin_pn_offset.setRange(0, 63)
        self.spin_pn_offset.setValue(2)
        gg.addWidget(self.spin_pn_offset, 0, 6)

        gg.addWidget(QLabel("Length (Bytes):"), 1, 0)
        self.spin_pn_length = QSpinBox()
        self.spin_pn_length.setRange(1, 63)
        self.spin_pn_length.setValue(6)
        gg.addWidget(self.spin_pn_length, 1, 1)

        gg.addWidget(QLabel("PNC 计数模式:"), 1, 2)
        self.combo_counting_mode = QComboBox()
        self.combo_counting_mode.addItem("FROM_NM_MESSAGE (含 Offset)", "COMM_PNC_ID_COUNT_FROM_NM_MESSAGE")
        self.combo_counting_mode.addItem("FROM_PNC_VECTOR (向量零基)", "COMM_PNC_ID_COUNT_FROM_PNC_VECTOR")
        gg.addWidget(self.combo_counting_mode, 1, 3)

        self.chk_comm_pnc_support = QCheckBox("ComMPncSupport")
        gg.addWidget(self.chk_comm_pnc_support, 1, 4)

        self.apply_info_btn = QPushButton("应用 PNC 参数")
        self.apply_info_btn.clicked.connect(self._on_apply_info)
        gg.addWidget(self.apply_info_btn, 1, 5)

        self.sync_mask_btn = QPushButton("同步 Mask 掩码")
        self.sync_mask_btn.setToolTip("根据当前全部 ComMPnc ID 精确重算 CanNmPnFilterMaskByte")
        self.sync_mask_btn.clicked.connect(self._on_sync_mask)
        gg.addWidget(self.sync_mask_btn, 1, 6)

        layout.addWidget(self.global_box)

        # Toolbar
        top = QHBoxLayout()
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("按 PNC 名称 / ID / ComMChannel / IPduGroup 过滤...")
        self.search_edit.textChanged.connect(self._apply_filter)
        top.addWidget(self.search_edit, 1)

        self.delete_pnc_btn = QPushButton("删除 ComMPnc")
        self.delete_pnc_btn.setEnabled(False)
        self.delete_pnc_btn.clicked.connect(self._on_delete_pnc)
        top.addWidget(self.delete_pnc_btn)

        self.locate_btn = QPushButton("在基础编辑器中定位")
        self.locate_btn.setEnabled(False)
        self.locate_btn.clicked.connect(self._on_locate)
        top.addWidget(self.locate_btn)
        layout.addLayout(top)

        # Splitter: Left/Top ComMPnc table, Right/Bottom Byte x Bit Filter Mask matrix
        splitter = QSplitter(Qt.Vertical)

        self.pnc_table = QTableWidget(0, 8)
        self.pnc_table.setHorizontalHeaderLabels([
            "PNC 名称",
            "PNC ID",
            "位置 (Byte.Bit)",
            "Mask 位",
            "ComMChannelPerPnc",
            "ComMIpduGroupsPerPnc",
            "路由组 / ComSignal",
            "状态",
        ])
        _configure_table(self.pnc_table)
        self.pnc_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        self.pnc_table.itemSelectionChanged.connect(self._on_selection_changed)
        splitter.addWidget(self.pnc_table)

        self.matrix_box = QGroupBox("PNC Byte × Bit 过滤掩码矩阵 (勾选/取消以切换 FilterMaskBit)")
        mv = QVBoxLayout(self.matrix_box)
        mv.setContentsMargins(6, 6, 6, 6)
        self.matrix_table = QTableWidget(0, 10)
        self.matrix_table.setHorizontalHeaderLabels([
            "Byte 字节",
            "Mask 值",
            "Bit 0",
            "Bit 1",
            "Bit 2",
            "Bit 3",
            "Bit 4",
            "Bit 5",
            "Bit 6",
            "Bit 7",
        ])
        self.matrix_table.verticalHeader().setVisible(False)
        self.matrix_table.setAlternatingRowColors(False)
        for col in range(10):
            self.matrix_table.horizontalHeader().setSectionResizeMode(
                col, QHeaderView.Stretch if col >= 2 else QHeaderView.ResizeToContents
            )
        self.matrix_table.itemChanged.connect(self._on_matrix_item_changed)
        mv.addWidget(self.matrix_table)
        splitter.addWidget(self.matrix_box)
        splitter.setStretchFactor(0, 2)
        splitter.setStretchFactor(1, 2)
        layout.addWidget(splitter, 1)

        # Inline ComMPnc editor
        self.editor_box = QGroupBox("新建 / 编辑 ComMPnc 局部网络簇")
        eg = QGridLayout(self.editor_box)

        eg.addWidget(QLabel("PNC 名称:"), 0, 0)
        self.edit_pnc_name = QLineEdit()
        self.edit_pnc_name.setPlaceholderText("ComMPnc_16")
        eg.addWidget(self.edit_pnc_name, 0, 1)

        eg.addWidget(QLabel("PNC ID:"), 0, 2)
        self.spin_pnc_id = QSpinBox()
        self.spin_pnc_id.setRange(0, 511)
        self.spin_pnc_id.setValue(16)
        eg.addWidget(self.spin_pnc_id, 0, 3)

        eg.addWidget(QLabel("关联通道 (逗号分隔):"), 0, 4)
        self.edit_channels = QLineEdit()
        self.edit_channels.setPlaceholderText("CN_CAN00, ...")
        eg.addWidget(self.edit_channels, 0, 5)

        self.combo_add_channel = QComboBox()
        self.combo_add_channel.activated.connect(self._on_append_channel)
        eg.addWidget(self.combo_add_channel, 0, 6)

        eg.addWidget(QLabel("关联 IPduGroup (逗号分隔):"), 1, 0)
        self.edit_ipdu_groups = QLineEdit()
        self.edit_ipdu_groups.setPlaceholderText("ComIPduGroup_Pnc16_Tx, ...")
        eg.addWidget(self.edit_ipdu_groups, 1, 1, 1, 3)

        self.combo_add_ipdu_group = QComboBox()
        self.combo_add_ipdu_group.activated.connect(self._on_append_ipdu_group)
        eg.addWidget(self.combo_add_ipdu_group, 1, 4)

        self.btn_add_pnc = QPushButton("新建 ComMPnc")
        self.btn_add_pnc.clicked.connect(self._on_add_pnc)
        eg.addWidget(self.btn_add_pnc, 1, 5)

        self.btn_update_pnc = QPushButton("更新选中 PNC")
        self.btn_update_pnc.setEnabled(False)
        self.btn_update_pnc.clicked.connect(self._on_update_pnc)
        eg.addWidget(self.btn_update_pnc, 1, 6)

        layout.addWidget(self.editor_box)

    def _on_append_channel(self, index: int) -> None:
        if index <= 0:
            return
        name = self.combo_add_channel.currentText().split(" (", 1)[0].strip()
        cur = _parse_csv(self.edit_channels.text())
        if name and name not in cur:
            cur.append(name)
            self.edit_channels.setText(", ".join(cur))
        self.combo_add_channel.setCurrentIndex(0)

    def _on_append_ipdu_group(self, index: int) -> None:
        if index <= 0:
            return
        name = self.combo_add_ipdu_group.currentText().strip()
        cur = _parse_csv(self.edit_ipdu_groups.text())
        if name and name not in cur:
            cur.append(name)
            self.edit_ipdu_groups.setText(", ".join(cur))
        self.combo_add_ipdu_group.setCurrentIndex(0)

    def reload(self) -> None:
        has_cannm = self.service.is_module_loaded("CanNm")
        has_comm = self.service.is_module_loaded("ComM")
        has_any = has_cannm or has_comm
        self.empty_label.setVisible(not has_any)
        self.global_box.setEnabled(has_any)
        self.sync_mask_btn.setEnabled(has_cannm and has_comm)
        self.editor_box.setEnabled(has_comm)
        self.pnc_table.setEnabled(has_any)
        self.matrix_box.setEnabled(has_cannm or has_comm)

        if not has_any:
            self._pnc_info = None
            self._all_rows = []
            self._visible_rows = []
            self.pnc_table.setRowCount(0)
            self.matrix_table.setRowCount(0)
            return

        _populate_combo(self.combo_eira_pdu, self.service.list_ecuc_pdu_options())
        self.combo_add_channel.blockSignals(True)
        self.combo_add_channel.clear()
        self.combo_add_channel.addItem("+ 选择通道...", "")
        for lbl, ref_path in self.service.list_comm_channel_options():
            self.combo_add_channel.addItem(lbl, ref_path)
        self.combo_add_channel.blockSignals(False)

        self.combo_add_ipdu_group.blockSignals(True)
        self.combo_add_ipdu_group.clear()
        self.combo_add_ipdu_group.addItem("+ 选择 IPduGroup...", "")
        for lbl, ref_path in self.service.list_com_ipdu_group_options():
            self.combo_add_ipdu_group.addItem(lbl, ref_path)
        self.combo_add_ipdu_group.blockSignals(False)

        info = self.service.get_cannm_pnc_info()
        self._pnc_info = info
        if info is not None:
            self.chk_pn_eira.setChecked(bool(info.pn_eira_calc_enabled))
            if info.pn_reset_time_ms is not None:
                self.spin_pn_reset_ms.setValue(info.pn_reset_time_ms)
            _set_editable_combo(self.combo_eira_pdu, info.pn_eira_rx_pdu_ref or info.pn_eira_rx_pdu_name)
            if info.pn_info_offset is not None:
                self.spin_pn_offset.setValue(info.pn_info_offset)
            if info.pn_info_length is not None:
                self.spin_pn_length.setValue(info.pn_info_length)
            idx = self.combo_counting_mode.findData(info.counting_mode)
            if idx >= 0:
                self.combo_counting_mode.setCurrentIndex(idx)
            self.chk_comm_pnc_support.setChecked(bool(info.comm_pnc_support))

        self._all_rows = self.service.list_comm_pnc_rows()
        self._apply_filter()
        self._render_matrix()

    def _apply_filter(self) -> None:
        kw = self.search_edit.text().strip().lower()
        self._visible_rows = [
            r
            for r in self._all_rows
            if not kw
            or kw in r.pnc_name.lower()
            or (r.pnc_id is not None and kw in str(r.pnc_id))
            or any(kw in ch.lower() for ch in r.channel_names)
            or any(kw in g.lower() for g in r.ipdu_group_names)
        ]
        self._render_pnc_table()

    def _render_pnc_table(self) -> None:
        self.pnc_table.setRowCount(len(self._visible_rows))
        for row_idx, r in enumerate(self._visible_rows):
            coord = f"Byte {r.byte_index}.{r.bit_index}" if (r.byte_index is not None and r.bit_index is not None) else "-"
            status_text = "有异常" if r.has_issue else "正常"
            status_color = _ERROR_COLOR if r.has_issue else _OK_COLOR
            self.pnc_table.setItem(row_idx, 0, _ro_item(r.pnc_name, bold=True))
            self.pnc_table.setItem(row_idx, 1, _ro_item(str(r.pnc_id) if r.pnc_id is not None else "-"))
            self.pnc_table.setItem(row_idx, 2, _ro_item(coord))
            self.pnc_table.setItem(
                row_idx,
                3,
                _ro_item(
                    "已置位 (1)" if r.mask_bit_enabled else "未置位 (0)",
                    color=_OK_COLOR if r.mask_bit_enabled else _WARN_COLOR,
                ),
            )
            self.pnc_table.setItem(row_idx, 4, _ro_item(", ".join(r.channel_names) or "-"))
            self.pnc_table.setItem(row_idx, 5, _ro_item(", ".join(r.ipdu_group_names) or "-"))
            extra = ", ".join(r.routing_group_names + r.com_signal_names) or "-"
            self.pnc_table.setItem(row_idx, 6, _ro_item(extra))
            self.pnc_table.setItem(row_idx, 7, _ro_item(status_text, color=status_color, bold=r.has_issue))

        self.delete_pnc_btn.setEnabled(False)
        self.locate_btn.setEnabled(False)
        self.btn_update_pnc.setEnabled(False)

    def _render_matrix(self) -> None:
        self._updating_matrix = True
        try:
            info = self._pnc_info or CanNmPncInfo(pn_info_offset=2, pn_info_length=6)
            offset = info.pn_info_offset if info.pn_info_offset is not None else self.spin_pn_offset.value()
            length = info.pn_info_length if info.pn_info_length is not None else self.spin_pn_length.value()
            mode = info.counting_mode or "COMM_PNC_ID_COUNT_FROM_NM_MESSAGE"
            mask_map = info.filter_mask_bytes or {}

            by_coord: Dict[Tuple[int, int], List[ComMPncRow]] = {}
            for r in self._all_rows:
                if r.byte_index is not None and r.bit_index is not None:
                    by_coord.setdefault((r.byte_index, r.bit_index), []).append(r)

            self.matrix_table.setRowCount(length)
            for row_idx in range(length):
                nm_byte = offset + row_idx
                mask_val = int(mask_map.get(row_idx, 0)) & 0xFF
                b_item = _ro_item(f"Vec[{row_idx}] (NM Byte {nm_byte})", bold=True)
                b_item.setData(Qt.UserRole, row_idx)
                self.matrix_table.setItem(row_idx, 0, b_item)
                self.matrix_table.setItem(row_idx, 1, _ro_item(f"0x{mask_val:02X}"))

                for bit_idx in range(8):
                    pnc_id = bit_coord_to_pnc_id(row_idx, bit_idx, offset=offset, counting_mode=mode)
                    mapped = by_coord.get((row_idx, bit_idx), [])
                    bit_set = bool((mask_val >> bit_idx) & 1)
                    if mapped:
                        label = f"PNC{pnc_id}" if len(mapped) == 1 else f"冲突({len(mapped)})"
                    else:
                        label = f"{pnc_id}"
                    cell = QTableWidgetItem(label)
                    cell.setFlags(Qt.ItemIsEnabled | Qt.ItemIsSelectable | Qt.ItemIsUserCheckable)
                    cell.setCheckState(Qt.Checked if bit_set else Qt.Unchecked)
                    cell.setData(Qt.UserRole, (row_idx, bit_idx))
                    if len(mapped) > 1 or (mapped and not bit_set):
                        cell.setBackground(QBrush(_MASK_WARN_BG))
                        cell.setForeground(QBrush(_ERROR_COLOR if len(mapped) > 1 else _WARN_COLOR))
                    elif bit_set:
                        cell.setBackground(QBrush(_MASK_ACTIVE_BG))
                        cell.setForeground(QBrush(_OK_COLOR))
                    else:
                        cell.setForeground(QBrush(_MUTED_COLOR))
                    tip_names = ", ".join(m.pnc_name for m in mapped) if mapped else "未分配 ComMPnc"
                    cell.setToolTip(f"Vec[{row_idx}] (NM Byte {nm_byte}), Bit {bit_idx} -> PNC ID {pnc_id} ({tip_names})")
                    self.matrix_table.setItem(row_idx, 2 + bit_idx, cell)
        finally:
            self._updating_matrix = False

    def _on_matrix_item_changed(self, item: QTableWidgetItem) -> None:
        if self._updating_matrix or item.column() < 2:
            return
        coord = item.data(Qt.UserRole)
        if not isinstance(coord, tuple) or len(coord) != 2:
            return
        byte_idx, bit_idx = int(coord[0]), int(coord[1])
        info = self._pnc_info or CanNmPncInfo(pn_info_offset=2, pn_info_length=6)
        mask_map = dict(info.filter_mask_bytes or {})
        cur = int(mask_map.get(byte_idx, 0)) & 0xFF
        if item.checkState() == Qt.Checked:
            cur |= 1 << bit_idx
        else:
            cur &= ~(1 << bit_idx)
        mask_map[byte_idx] = cur
        try:
            self.service.update_cannm_pnc_info(filter_mask_bytes=mask_map)
        except (PreLockedError, Exception) as exc:
            QMessageBox.warning(self, "修改 FilterMask 失败", str(exc))
            self.reload()
            return
        self.changed.emit()
        self.reload()

    def _selected_row(self) -> Optional[ComMPncRow]:
        row = self.pnc_table.currentRow()
        if 0 <= row < len(self._visible_rows):
            return self._visible_rows[row]
        return None

    def _on_selection_changed(self) -> None:
        r = self._selected_row()
        has_sel = r is not None
        self.delete_pnc_btn.setEnabled(has_sel and self.service.is_module_loaded("ComM"))
        self.locate_btn.setEnabled(has_sel and bool(r and r.container_path))
        self.btn_update_pnc.setEnabled(has_sel and self.service.is_module_loaded("ComM"))
        if r is None:
            return
        self.edit_pnc_name.setText(r.pnc_name)
        if r.pnc_id is not None:
            self.spin_pnc_id.setValue(r.pnc_id)
        self.edit_channels.setText(", ".join(r.channel_names))
        self.edit_ipdu_groups.setText(", ".join(r.ipdu_group_names))

    def _on_apply_info(self) -> None:
        try:
            kwargs: Dict[str, object] = {}
            if self.service.is_module_loaded("CanNm"):
                kwargs.update(
                    pn_eira_calc_enabled=self.chk_pn_eira.isChecked(),
                    pn_reset_time_ms=self.spin_pn_reset_ms.value(),
                    pn_eira_rx_pdu_ref=(self.combo_eira_pdu.currentData() or self.combo_eira_pdu.currentText().strip()),
                    pn_info_offset=self.spin_pn_offset.value(),
                    pn_info_length=self.spin_pn_length.value(),
                )
            if self.service.is_module_loaded("ComM"):
                kwargs.update(
                    counting_mode=self.combo_counting_mode.currentData() or self.combo_counting_mode.currentText(),
                    comm_pnc_support=self.chk_comm_pnc_support.isChecked(),
                )
            self.service.update_cannm_pnc_info(**kwargs)
        except (PreLockedError, Exception) as exc:
            QMessageBox.warning(self, "应用 PNC 参数失败", str(exc))
            return
        self.changed.emit()
        self.reload()

    def _on_sync_mask(self) -> None:
        from PySide6.QtWidgets import QDialog

        from .auto_fix_confirm_dialog import AutoFixConfirmDialog, AutoFixItem

        try:
            old_mask, new_mask, pnc_ids, old_len, new_len = self.service.preview_sync_pnc_filter_mask()
        except (PreLockedError, Exception) as exc:
            QMessageBox.warning(self, "同步 FilterMask 失败", str(exc))
            return

        diff_lines = []
        if old_len != new_len:
            diff_lines.append(f"• CanNmPnInfoLength：{old_len} → {new_len}")
        for idx in sorted(set(old_mask) | set(new_mask)):
            ov = old_mask.get(idx, 0)
            nv = new_mask.get(idx, 0)
            if ov != nv or idx not in old_mask:
                diff_lines.append(f"• CanNmPnFilterMaskByte[{idx}]：0x{ov:02X} → 0x{nv:02X}")
        if not diff_lines:
            diff_lines.append("• 当前 CanNmPnFilterMaskByte 已与全部 ComMPnc ID 一致（无字节变化）")

        pnc_text = ", ".join(str(p) for p in pnc_ids) if pnc_ids else "无"
        item = AutoFixItem(
            item_id="cannm:sync_pnc_mask",
            title="同步 CanNm PNC FilterMask 掩码",
            severity="warning",
            code="CANNM_PNC_MASK_MISMATCH",
            module_name="CanNm, ComM",
            location="/CanNm/CanNmGlobalConfig/CanNmPnInfo",
            cause=f"当前工程包含 ComMPnc ID：[{pnc_text}]，需要将 CanNmPnFilterMaskByte 位掩码与活跃 PNC ID 对齐。",
            plan="预期具体变更：\n" + "\n".join(diff_lines),
            risk_note="仅修改工作台内存配置，点击工作台「确定」提交到撤销栈（Ctrl+Z 可回退），点「取消」或「恢复」可回滚。",
        )
        dialog = AutoFixConfirmDialog([item], batch=False, parent=self)
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return

        try:
            self.service.sync_pnc_filter_mask()
        except (PreLockedError, Exception) as exc:
            QMessageBox.warning(self, "同步 FilterMask 失败", str(exc))
            return
        self.changed.emit()
        self.reload()

    def _on_add_pnc(self) -> None:
        try:
            self.service.add_comm_pnc(
                pnc_name=self.edit_pnc_name.text().strip(),
                pnc_id=self.spin_pnc_id.value(),
                channel_refs=_parse_csv(self.edit_channels.text()),
                ipdu_group_refs=_parse_csv(self.edit_ipdu_groups.text()),
                sync_mask=True,
            )
        except (PreLockedError, Exception) as exc:
            QMessageBox.warning(self, "新建 ComMPnc 失败", str(exc))
            return
        self.changed.emit()
        self.reload()

    def _on_update_pnc(self) -> None:
        r = self._selected_row()
        if r is None:
            return
        try:
            self.service.update_comm_pnc(
                r.pnc_name,
                pnc_id=self.spin_pnc_id.value(),
                channel_refs=_parse_csv(self.edit_channels.text()),
                ipdu_group_refs=_parse_csv(self.edit_ipdu_groups.text()),
                sync_mask=True,
            )
        except (PreLockedError, Exception) as exc:
            QMessageBox.warning(self, "更新 ComMPnc 失败", str(exc))
            return
        self.changed.emit()
        self.reload()

    def _on_delete_pnc(self) -> None:
        r = self._selected_row()
        if r is None:
            return
        try:
            self.service.delete_comm_pnc(r.pnc_name, sync_mask=True)
        except (PreLockedError, Exception) as exc:
            QMessageBox.warning(self, "删除 ComMPnc 失败", str(exc))
            return
        self.changed.emit()
        self.reload()

    def _on_locate(self) -> None:
        r = self._selected_row()
        if r and r.container_path:
            self.locate_requested.emit("ComM", r.container_path)

    def focus_container(self, container_path: str) -> None:
        if not container_path:
            return
        for row_idx, r in enumerate(self._visible_rows):
            if r.container_path == container_path:
                self.pnc_table.selectRow(row_idx)
                return


# ----------------------------------------------------------------------
# Tab 9 Sub-tab 1: IpduM Multiplexed PDU
# ----------------------------------------------------------------------


class IpduMWidget(QWidget):
    """Manage ``IpduMGeneral``, ``IpduMTxPathway`` / ``IpduMRxPathway``, and 8×N segment layout."""

    changed = Signal()
    locate_requested = Signal(str, str)

    def __init__(self, service: CommunicationWorkbenchService, parent: Optional[QWidget] = None):
        super().__init__(parent)
        self.service = service
        self._all_rows: List[IpduMPathwayRow] = []
        self._visible_rows: List[IpduMPathwayRow] = []
        self._setup_ui()

    def _setup_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(6, 6, 6, 6)
        layout.setSpacing(6)

        self.empty_label = QLabel("当前工程未加载 IpduM 模块，暂无多路复用通道可显示。")
        self.empty_label.setStyleSheet("color: #666; font-style: italic; padding: 8px;")
        layout.addWidget(self.empty_label)

        # Global strip
        self.global_box = QGroupBox("IpduM 全局参数 (IpduMGeneral)")
        gl = QHBoxLayout(self.global_box)
        self.chk_static_part_exists = QCheckBox("IpduMStaticPartExists")
        gl.addWidget(self.chk_static_part_exists)

        gl.addWidget(QLabel("HeaderByteOrder:"))
        self.combo_header_byte_order = QComboBox()
        self.combo_header_byte_order.addItem("(默认)", "")
        self.combo_header_byte_order.addItem("BIG_ENDIAN", "BIG_ENDIAN")
        self.combo_header_byte_order.addItem("LITTLE_ENDIAN", "LITTLE_ENDIAN")
        gl.addWidget(self.combo_header_byte_order)

        gl.addWidget(QLabel("TxTimeBase(ms):"))
        self.spin_tx_time_base_ms = QDoubleSpinBox()
        self.spin_tx_time_base_ms.setRange(0.0, 10000.0)
        self.spin_tx_time_base_ms.setDecimals(2)
        self.spin_tx_time_base_ms.setValue(10.0)
        gl.addWidget(self.spin_tx_time_base_ms)

        gl.addWidget(QLabel("RxTimeBase(ms):"))
        self.spin_rx_time_base_ms = QDoubleSpinBox()
        self.spin_rx_time_base_ms.setRange(0.0, 10000.0)
        self.spin_rx_time_base_ms.setDecimals(2)
        self.spin_rx_time_base_ms.setValue(10.0)
        gl.addWidget(self.spin_rx_time_base_ms)

        gl.addStretch()
        self.apply_global_btn = QPushButton("应用全局配置")
        self.apply_global_btn.clicked.connect(self._on_apply_global)
        gl.addWidget(self.apply_global_btn)
        layout.addWidget(self.global_box)

        # Toolbar
        top = QHBoxLayout()
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("按 Pathway / Mux PDU / Static / Dynamic PDU 过滤...")
        self.search_edit.textChanged.connect(self._apply_filter)
        top.addWidget(self.search_edit, 1)

        self.dir_filter = QComboBox()
        self.dir_filter.addItems(["全部方向", "TX", "RX"])
        self.dir_filter.currentTextChanged.connect(self._apply_filter)
        top.addWidget(self.dir_filter)

        self.delete_btn = QPushButton("删除 Pathway")
        self.delete_btn.setEnabled(False)
        self.delete_btn.clicked.connect(self._on_delete_pathway)
        top.addWidget(self.delete_btn)

        self.locate_btn = QPushButton("在基础编辑器中定位")
        self.locate_btn.setEnabled(False)
        self.locate_btn.clicked.connect(self._on_locate)
        top.addWidget(self.locate_btn)
        layout.addLayout(top)

        # Splitter: Pathway table + 8xN segment grid
        splitter = QSplitter(Qt.Horizontal)

        self.table = QTableWidget(0, 10)
        self.table.setHorizontalHeaderLabels([
            "Pathway 名称",
            "方向",
            "Mux PDU",
            "字节序",
            "触发模式",
            "Selector",
            "Static Part",
            "Dynamic Parts",
            "HandleId",
            "状态",
        ])
        _configure_table(self.table)
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        self.table.itemSelectionChanged.connect(self._on_selection_changed)
        splitter.addWidget(self.table)

        self.grid_box = QGroupBox("复用帧 8×N 段位图 ([S]=Selector, [ST]=Static, [D*]=Dynamic)")
        gv = QVBoxLayout(self.grid_box)
        gv.setContentsMargins(6, 6, 6, 6)
        self.bitgrid_table = QTableWidget(0, 8)
        self.bitgrid_table.setHorizontalHeaderLabels([f"Bit {b}" for b in range(7, -1, -1)])
        self.bitgrid_table.setAlternatingRowColors(False)
        for col in range(8):
            self.bitgrid_table.horizontalHeader().setSectionResizeMode(col, QHeaderView.Stretch)
        gv.addWidget(self.bitgrid_table)
        splitter.addWidget(self.grid_box)
        splitter.setStretchFactor(0, 3)
        splitter.setStretchFactor(1, 2)
        layout.addWidget(splitter, 1)

        # Pathway editor + dynamic branch adder
        self.editor_box = QGroupBox("新建 / 编辑 IpduM Pathway")
        eg = QGridLayout(self.editor_box)

        eg.addWidget(QLabel("Pathway 名称:"), 0, 0)
        self.edit_pathway_name = QLineEdit()
        self.edit_pathway_name.setPlaceholderText("MuxFrame_TxPathway")
        eg.addWidget(self.edit_pathway_name, 0, 1)

        eg.addWidget(QLabel("方向:"), 0, 2)
        self.combo_direction = QComboBox()
        self.combo_direction.addItems(["TX", "RX"])
        eg.addWidget(self.combo_direction, 0, 3)

        eg.addWidget(QLabel("Mux PDU:"), 0, 4)
        self.combo_mux_pdu = QComboBox()
        self.combo_mux_pdu.setEditable(True)
        eg.addWidget(self.combo_mux_pdu, 0, 5)

        eg.addWidget(QLabel("字节序:"), 0, 6)
        self.combo_byte_order = QComboBox()
        self.combo_byte_order.addItems(["BIG_ENDIAN", "LITTLE_ENDIAN"])
        eg.addWidget(self.combo_byte_order, 0, 7)

        eg.addWidget(QLabel("触发模式:"), 1, 0)
        self.combo_trigger_mode = QComboBox()
        self.combo_trigger_mode.addItems([
            "DYNAMIC_PART_TRIGGER",
            "STATIC_PART_TRIGGER",
            "STATIC_OR_DYNAMIC_PART_TRIGGER",
            "NONE",
        ])
        eg.addWidget(self.combo_trigger_mode, 1, 1)

        eg.addWidget(QLabel("Selector Pos:"), 1, 2)
        self.spin_selector_pos = QSpinBox()
        self.spin_selector_pos.setRange(0, 511)
        eg.addWidget(self.spin_selector_pos, 1, 3)

        eg.addWidget(QLabel("Selector Len:"), 1, 4)
        self.spin_selector_len = QSpinBox()
        self.spin_selector_len.setRange(1, 32)
        self.spin_selector_len.setValue(8)
        eg.addWidget(self.spin_selector_len, 1, 5)

        eg.addWidget(QLabel("Static PDU:"), 1, 6)
        self.combo_static_pdu = QComboBox()
        self.combo_static_pdu.setEditable(True)
        eg.addWidget(self.combo_static_pdu, 1, 7)

        eg.addWidget(QLabel("Static Segments (pos:len):"), 2, 0)
        self.edit_static_segments = QLineEdit()
        self.edit_static_segments.setPlaceholderText("8:8, 24:16")
        eg.addWidget(self.edit_static_segments, 2, 1, 1, 3)

        self.btn_add_pathway = QPushButton("新建 Pathway")
        self.btn_add_pathway.clicked.connect(self._on_add_pathway)
        eg.addWidget(self.btn_add_pathway, 2, 5)

        self.btn_update_pathway = QPushButton("更新选中 Pathway")
        self.btn_update_pathway.setEnabled(False)
        self.btn_update_pathway.clicked.connect(self._on_update_pathway)
        eg.addWidget(self.btn_update_pathway, 2, 6, 1, 2)

        layout.addWidget(self.editor_box)

        self.dyn_box = QGroupBox("追加动态分支 (Dynamic Part)")
        dg = QHBoxLayout(self.dyn_box)
        dg.addWidget(QLabel("分支名:"))
        self.edit_dyn_part_name = QLineEdit()
        self.edit_dyn_part_name.setPlaceholderText("DynBranch_m0")
        dg.addWidget(self.edit_dyn_part_name, 1)

        dg.addWidget(QLabel("Selector 值:"))
        self.spin_dyn_selector_val = QSpinBox()
        self.spin_dyn_selector_val.setRange(0, 65535)
        dg.addWidget(self.spin_dyn_selector_val)

        dg.addWidget(QLabel("分支 PDU:"))
        self.combo_dyn_pdu = QComboBox()
        self.combo_dyn_pdu.setEditable(True)
        dg.addWidget(self.combo_dyn_pdu, 1)

        dg.addWidget(QLabel("Segments:"))
        self.edit_dyn_segments = QLineEdit()
        self.edit_dyn_segments.setPlaceholderText("16:32")
        dg.addWidget(self.edit_dyn_segments, 1)

        self.btn_add_dynamic_part = QPushButton("添加动态分支")
        self.btn_add_dynamic_part.setEnabled(False)
        self.btn_add_dynamic_part.clicked.connect(self._on_add_dynamic_part)
        dg.addWidget(self.btn_add_dynamic_part)
        layout.addWidget(self.dyn_box)

    def reload(self) -> None:
        loaded = self.service.is_module_loaded("IpduM")
        self.empty_label.setVisible(not loaded)
        self.global_box.setEnabled(loaded)
        self.table.setEnabled(loaded)
        self.editor_box.setEnabled(loaded)
        self.dyn_box.setEnabled(loaded)

        if not loaded:
            self._all_rows = []
            self._visible_rows = []
            self.table.setRowCount(0)
            self.bitgrid_table.setRowCount(0)
            return

        pdu_opts = self.service.list_ecuc_pdu_options()
        _populate_combo(self.combo_mux_pdu, pdu_opts)
        _populate_combo(self.combo_static_pdu, pdu_opts)
        _populate_combo(self.combo_dyn_pdu, pdu_opts)

        g = self.service.get_ipdum_global_config()
        if g is not None:
            self.chk_static_part_exists.setChecked(bool(g.static_part_exists))
            _set_editable_combo(self.combo_header_byte_order, g.header_byte_order)
            if g.tx_time_base_sec is not None:
                self.spin_tx_time_base_ms.setValue(g.tx_time_base_sec * 1000.0)
            if g.rx_time_base_sec is not None:
                self.spin_rx_time_base_ms.setValue(g.rx_time_base_sec * 1000.0)

        self._all_rows = self.service.list_ipdum_pathway_rows()
        self._apply_filter()

    def _apply_filter(self) -> None:
        kw = self.search_edit.text().strip().lower()
        d_filt = self.dir_filter.currentText()
        self._visible_rows = [
            r
            for r in self._all_rows
            if (d_filt == "全部方向" or r.direction == d_filt)
            and (
                not kw
                or kw in r.pathway_name.lower()
                or kw in r.mux_pdu_name.lower()
                or (r.static_part is not None and kw in r.static_part.pdu_name.lower())
                or any(kw in d.pdu_name.lower() for d in r.dynamic_parts)
            )
        ]
        self._render_table()

    def _render_table(self) -> None:
        self.table.setRowCount(len(self._visible_rows))
        for row_idx, r in enumerate(self._visible_rows):
            sel_txt = (
                f"{r.selector_position}:{r.selector_length}"
                if r.selector_position is not None and r.selector_length is not None
                else "-"
            )
            static_txt = r.static_part.pdu_name if r.static_part else "-"
            dyn_txt = (
                ", ".join(
                    f"m{d.selector_value}={d.pdu_name}" if d.selector_value is not None else d.pdu_name
                    for d in r.dynamic_parts
                )
                or "-"
            )
            status_txt = "有异常" if r.has_issue else "正常"
            self.table.setItem(row_idx, 0, _ro_item(r.pathway_name, bold=True))
            self.table.setItem(row_idx, 1, _ro_item(r.direction))
            self.table.setItem(row_idx, 2, _ro_item(r.mux_pdu_name or "-"))
            self.table.setItem(row_idx, 3, _ro_item(r.byte_order or "-"))
            self.table.setItem(row_idx, 4, _ro_item(r.trigger_mode or "-"))
            self.table.setItem(row_idx, 5, _ro_item(sel_txt))
            self.table.setItem(row_idx, 6, _ro_item(static_txt))
            self.table.setItem(row_idx, 7, _ro_item(dyn_txt))
            self.table.setItem(row_idx, 8, _ro_item(str(r.handle_id) if r.handle_id is not None else "-"))
            self.table.setItem(
                row_idx,
                9,
                _ro_item(status_txt, color=_ERROR_COLOR if r.has_issue else _OK_COLOR, bold=r.has_issue),
            )

        self.delete_btn.setEnabled(False)
        self.locate_btn.setEnabled(False)
        self.btn_update_pathway.setEnabled(False)
        self.btn_add_dynamic_part.setEnabled(False)
        if self._visible_rows:
            self.table.selectRow(0)
        else:
            self.bitgrid_table.setRowCount(0)

    def _selected_row(self) -> Optional[IpduMPathwayRow]:
        row = self.table.currentRow()
        if 0 <= row < len(self._visible_rows):
            return self._visible_rows[row]
        return None

    def _on_selection_changed(self) -> None:
        r = self._selected_row()
        has_sel = r is not None
        self.delete_btn.setEnabled(has_sel)
        self.locate_btn.setEnabled(has_sel and bool(r and r.container_path))
        self.btn_update_pathway.setEnabled(has_sel)
        self.btn_add_dynamic_part.setEnabled(has_sel)
        if r is None:
            self.bitgrid_table.setRowCount(0)
            return

        self.edit_pathway_name.setText(r.pathway_name)
        idx_dir = self.combo_direction.findText(r.direction)
        if idx_dir >= 0:
            self.combo_direction.setCurrentIndex(idx_dir)
        _set_editable_combo(self.combo_mux_pdu, r.mux_pdu_ref or r.mux_pdu_name)
        _set_editable_combo(self.combo_byte_order, r.byte_order or "BIG_ENDIAN")
        if r.trigger_mode:
            _set_editable_combo(self.combo_trigger_mode, r.trigger_mode)
        if r.selector_position is not None:
            self.spin_selector_pos.setValue(r.selector_position)
        if r.selector_length is not None:
            self.spin_selector_len.setValue(r.selector_length)
        if r.static_part is not None:
            _set_editable_combo(self.combo_static_pdu, r.static_part.pdu_ref or r.static_part.pdu_name)
            self.edit_static_segments.setText(_format_segments_text(r.static_part.segments))
        else:
            self.combo_static_pdu.setEditText("")
            self.edit_static_segments.clear()

        self._render_bitgrid(r)

    def _render_bitgrid(self, r: IpduMPathwayRow) -> None:
        byte_len = r.mux_pdu_length if (r.mux_pdu_length and r.mux_pdu_length > 0) else 8
        byte_order = r.byte_order or "BIG_ENDIAN"
        cell_tags: Dict[Tuple[int, int], List[str]] = {}
        cell_bgs: Dict[Tuple[int, int], QColor] = {}

        if r.selector_position is not None and r.selector_length is not None and r.selector_length > 0:
            for b in compute_signal_bits(r.selector_position, r.selector_length, byte_order):
                if b[0] >= byte_len:
                    byte_len = b[0] + 1
                cell_tags.setdefault(b, []).append("S")
                cell_bgs.setdefault(b, _SEL_BG)

        if r.static_part is not None:
            for pos, slen in r.static_part.segments:
                for b in compute_signal_bits(pos, slen, byte_order):
                    if b[0] >= byte_len:
                        byte_len = b[0] + 1
                    cell_tags.setdefault(b, []).append("ST")
                    cell_bgs.setdefault(b, _STATIC_BG)

        for idx, dp in enumerate(r.dynamic_parts):
            tag = f"D{dp.selector_value}" if dp.selector_value is not None else f"D{idx}"
            bg = _DYN_PALETTE[idx % len(_DYN_PALETTE)]
            for pos, slen in dp.segments:
                for b in compute_signal_bits(pos, slen, byte_order):
                    if b[0] >= byte_len:
                        byte_len = b[0] + 1
                    cell_tags.setdefault(b, []).append(tag)
                    cell_bgs.setdefault(b, bg)

        self.bitgrid_table.setRowCount(byte_len)
        self.bitgrid_table.setVerticalHeaderLabels([f"Byte {i}" for i in range(byte_len)])
        self.bitgrid_table.verticalHeader().setVisible(True)
        for byte_idx in range(byte_len):
            for col_idx, bit_idx in enumerate(range(7, -1, -1)):
                tags = cell_tags.get((byte_idx, bit_idx), [])
                txt = "/".join(dict.fromkeys(tags)) if tags else ""
                has_static_or_sel_overlap = (
                    ("S" in tags and len(set(tags)) > 1)
                    or ("ST" in tags and len([t for t in set(tags) if t != "ST"]) > 0)
                )
                bg = QColor("#f8d7da") if has_static_or_sel_overlap else cell_bgs.get((byte_idx, bit_idx))
                fg = _ERROR_COLOR if has_static_or_sel_overlap else None
                self.bitgrid_table.setItem(byte_idx, col_idx, _ro_item(txt, color=fg, bg=bg))

    def _on_apply_global(self) -> None:
        try:
            self.service.update_ipdum_global_config(
                static_part_exists=self.chk_static_part_exists.isChecked(),
                header_byte_order=self.combo_header_byte_order.currentData() or self.combo_header_byte_order.currentText(),
                tx_time_base_ms=self.spin_tx_time_base_ms.value(),
                rx_time_base_ms=self.spin_rx_time_base_ms.value(),
            )
        except (PreLockedError, Exception) as exc:
            QMessageBox.warning(self, "应用 IpduM 全局配置失败", str(exc))
            return
        self.changed.emit()
        self.reload()

    def _on_add_pathway(self) -> None:
        try:
            static_segs = _parse_segments_text(self.edit_static_segments.text())
            self.service.add_ipdum_pathway(
                pathway_name=self.edit_pathway_name.text().strip(),
                direction=self.combo_direction.currentText(),
                mux_pdu_ref=(self.combo_mux_pdu.currentData() or self.combo_mux_pdu.currentText().strip()),
                selector_position=self.spin_selector_pos.value(),
                selector_length=self.spin_selector_len.value(),
                byte_order=self.combo_byte_order.currentText(),
                trigger_mode=self.combo_trigger_mode.currentText(),
                static_pdu_ref=(self.combo_static_pdu.currentData() or self.combo_static_pdu.currentText().strip()),
                static_segments=static_segs,
            )
        except (PreLockedError, Exception) as exc:
            QMessageBox.warning(self, "新建 IpduM Pathway 失败", str(exc))
            return
        self.changed.emit()
        self.reload()

    def _on_update_pathway(self) -> None:
        r = self._selected_row()
        if r is None:
            return
        try:
            static_segs = _parse_segments_text(self.edit_static_segments.text())
            self.service.update_ipdum_pathway(
                r.pathway_name,
                mux_pdu_ref=(self.combo_mux_pdu.currentData() or self.combo_mux_pdu.currentText().strip()),
                selector_position=self.spin_selector_pos.value(),
                selector_length=self.spin_selector_len.value(),
                byte_order=self.combo_byte_order.currentText(),
                trigger_mode=self.combo_trigger_mode.currentText(),
                static_pdu_ref=(self.combo_static_pdu.currentData() or self.combo_static_pdu.currentText().strip()),
                static_segments=static_segs,
            )
        except (PreLockedError, Exception) as exc:
            QMessageBox.warning(self, "更新 IpduM Pathway 失败", str(exc))
            return
        self.changed.emit()
        self.reload()

    def _on_add_dynamic_part(self) -> None:
        r = self._selected_row()
        if r is None:
            return
        try:
            segs = _parse_segments_text(self.edit_dyn_segments.text())
            self.service.add_ipdum_dynamic_part(
                r.pathway_name,
                part_name=self.edit_dyn_part_name.text().strip() or f"{r.pathway_name}_m{self.spin_dyn_selector_val.value()}",
                pdu_ref=(self.combo_dyn_pdu.currentData() or self.combo_dyn_pdu.currentText().strip()),
                selector_value=self.spin_dyn_selector_val.value(),
                segments=segs,
            )
        except (PreLockedError, Exception) as exc:
            QMessageBox.warning(self, "添加动态分支失败", str(exc))
            return
        self.changed.emit()
        self.reload()

    def _on_delete_pathway(self) -> None:
        r = self._selected_row()
        if r is None:
            return
        try:
            self.service.delete_ipdum_pathway(r.pathway_name)
        except (PreLockedError, Exception) as exc:
            QMessageBox.warning(self, "删除 IpduM Pathway 失败", str(exc))
            return
        self.changed.emit()
        self.reload()

    def _on_locate(self) -> None:
        r = self._selected_row()
        if r and r.container_path:
            self.locate_requested.emit("IpduM", r.container_path)

    def focus_container(self, container_path: str) -> None:
        if not container_path:
            return
        for row_idx, r in enumerate(self._visible_rows):
            if r.container_path and (container_path == r.container_path or container_path.startswith(r.container_path + "/")):
                self.table.selectRow(row_idx)
                return


# ----------------------------------------------------------------------
# Tab 9 Sub-tab 2: SecOC Secure Communication
# ----------------------------------------------------------------------


class SecOCWidget(QWidget):
    """Manage ``SecOCGeneral``, ``SecOCTx/RxPduProcessing``, and PduR chain wiring."""

    changed = Signal()
    locate_requested = Signal(str, str)

    def __init__(self, service: CommunicationWorkbenchService, parent: Optional[QWidget] = None):
        super().__init__(parent)
        self.service = service
        self._all_rows: List[SecOCPduRow] = []
        self._visible_rows: List[SecOCPduRow] = []
        self._setup_ui()

    def _setup_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(6, 6, 6, 6)
        layout.setSpacing(6)

        self.empty_label = QLabel("当前工程未加载 SecOC 模块，暂无安全通信通道可显示。")
        self.empty_label.setStyleSheet("color: #666; font-style: italic; padding: 8px;")
        layout.addWidget(self.empty_label)

        # Global strip
        self.global_box = QGroupBox("SecOC 全局配置 (SecOCGeneral)")
        gl = QHBoxLayout(self.global_box)
        gl.addWidget(QLabel("QueryFreshness:"))
        self.combo_query_fv = QComboBox()
        self.combo_query_fv.addItems(["CFUNC", "NONE", "RTE"])
        gl.addWidget(self.combo_query_fv)

        self.chk_forced_pass = QCheckBox("EnableForcedPassOverride")
        gl.addWidget(self.chk_forced_pass)

        self.chk_ignore_verify = QCheckBox("IgnoreVerificationResult")
        gl.addWidget(self.chk_ignore_verify)

        self.chk_use_tx_fv = QCheckBox("UseGetTxFreshness")
        gl.addWidget(self.chk_use_tx_fv)

        self.chk_use_rx_fv = QCheckBox("UseGetRxFreshness")
        gl.addWidget(self.chk_use_rx_fv)

        gl.addStretch()
        self.apply_global_btn = QPushButton("应用全局配置")
        self.apply_global_btn.clicked.connect(self._on_apply_global)
        gl.addWidget(self.apply_global_btn)
        layout.addWidget(self.global_box)

        # Toolbar
        top = QHBoxLayout()
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("按 SecOC 名称 / Authentic / Secured PDU / CsmJob 过滤...")
        self.search_edit.textChanged.connect(self._apply_filter)
        top.addWidget(self.search_edit, 1)

        self.dir_filter = QComboBox()
        self.dir_filter.addItems(["全部方向", "TX", "RX"])
        self.dir_filter.currentTextChanged.connect(self._apply_filter)
        top.addWidget(self.dir_filter)

        self.delete_btn = QPushButton("删除处理项")
        self.delete_btn.setEnabled(False)
        self.delete_btn.clicked.connect(self._on_delete)
        top.addWidget(self.delete_btn)

        self.locate_btn = QPushButton("在基础编辑器中定位")
        self.locate_btn.setEnabled(False)
        self.locate_btn.clicked.connect(self._on_locate)
        top.addWidget(self.locate_btn)
        layout.addLayout(top)

        # Table
        self.table = QTableWidget(0, 10)
        self.table.setHorizontalHeaderLabels([
            "处理名称",
            "方向",
            "DataId",
            "FV (Id/Len/Tx)",
            "MAC / Hdr (bit)",
            "Authentic PDU",
            "Secured PDU (结构)",
            "CsmJob",
            "PduR 链路",
            "状态",
        ])
        _configure_table(self.table)
        self.table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        self.table.itemSelectionChanged.connect(self._on_selection_changed)
        layout.addWidget(self.table, 1)

        # Inline editor
        self.editor_box = QGroupBox("新建 / 编辑 SecOC PDU 处理 (SecOCTxPduProcessing / SecOCRxPduProcessing)")
        eg = QGridLayout(self.editor_box)

        eg.addWidget(QLabel("处理名称:"), 0, 0)
        self.edit_name = QLineEdit()
        self.edit_name.setPlaceholderText("SecOC_TxFrame_0")
        eg.addWidget(self.edit_name, 0, 1)

        eg.addWidget(QLabel("方向:"), 0, 2)
        self.combo_direction = QComboBox()
        self.combo_direction.addItems(["TX", "RX"])
        eg.addWidget(self.combo_direction, 0, 3)

        eg.addWidget(QLabel("DataId:"), 0, 4)
        self.spin_data_id = QSpinBox()
        self.spin_data_id.setRange(0, 65535)
        self.spin_data_id.setValue(1)
        eg.addWidget(self.spin_data_id, 0, 5)

        eg.addWidget(QLabel("FV ID:"), 0, 6)
        self.spin_fv_id = QSpinBox()
        self.spin_fv_id.setRange(0, 65535)
        eg.addWidget(self.spin_fv_id, 0, 7)

        eg.addWidget(QLabel("FV Len (bit):"), 1, 0)
        self.spin_fv_len = QSpinBox()
        self.spin_fv_len.setRange(0, 64)
        self.spin_fv_len.setValue(64)
        eg.addWidget(self.spin_fv_len, 1, 1)

        eg.addWidget(QLabel("FV TxLen (bit):"), 1, 2)
        self.spin_fv_tx_len = QSpinBox()
        self.spin_fv_tx_len.setRange(0, 64)
        self.spin_fv_tx_len.setValue(16)
        eg.addWidget(self.spin_fv_tx_len, 1, 3)

        eg.addWidget(QLabel("MAC TxLen (bit):"), 1, 4)
        self.spin_auth_tx_len = QSpinBox()
        self.spin_auth_tx_len.setRange(0, 512)
        self.spin_auth_tx_len.setValue(24)
        eg.addWidget(self.spin_auth_tx_len, 1, 5)

        eg.addWidget(QLabel("Header (Byte):"), 1, 6)
        self.spin_header_len = QSpinBox()
        self.spin_header_len.setRange(0, 4)
        self.spin_header_len.setValue(0)
        eg.addWidget(self.spin_header_len, 1, 7)

        eg.addWidget(QLabel("Authentic PDU:"), 2, 0)
        self.combo_auth_pdu = QComboBox()
        self.combo_auth_pdu.setEditable(True)
        eg.addWidget(self.combo_auth_pdu, 2, 1)

        eg.addWidget(QLabel("Secured PDU:"), 2, 2)
        self.combo_secured_pdu = QComboBox()
        self.combo_secured_pdu.setEditable(True)
        eg.addWidget(self.combo_secured_pdu, 2, 3)

        eg.addWidget(QLabel("CsmJob:"), 2, 4)
        self.combo_csm_job = QComboBox()
        self.combo_csm_job.setEditable(True)
        eg.addWidget(self.combo_csm_job, 2, 5)

        eg.addWidget(QLabel("Processing:"), 2, 6)
        self.combo_pdu_processing = QComboBox()
        self.combo_pdu_processing.addItems(["IMMEDIATE", "DEFERRED"])
        eg.addWidget(self.combo_pdu_processing, 2, 7)

        eg.addWidget(QLabel("VerifyProp:"), 3, 0)
        self.combo_verify_prop = QComboBox()
        self.combo_verify_prop.addItems(["BOTH", "FAILURE_ONLY", "NONE"])
        eg.addWidget(self.combo_verify_prop, 3, 1)

        self.btn_add = QPushButton("新建处理项")
        self.btn_add.clicked.connect(self._on_add)
        eg.addWidget(self.btn_add, 3, 5)

        self.btn_update = QPushButton("更新选中项")
        self.btn_update.setEnabled(False)
        self.btn_update.clicked.connect(self._on_update)
        eg.addWidget(self.btn_update, 3, 6, 1, 2)

        layout.addWidget(self.editor_box)

        # PduR chain wiring strip
        self.chain_box = QGroupBox("PduR ↔ SecOC ↔ Com 双向链路补全")
        ch = QHBoxLayout(self.chain_box)
        ch.addWidget(QLabel("ComIPdu 名:"))
        self.combo_chain_com_ipdu = QComboBox()
        self.combo_chain_com_ipdu.setEditable(True)
        ch.addWidget(self.combo_chain_com_ipdu, 1)

        ch.addWidget(QLabel("CanIf PDU 名:"))
        self.combo_chain_canif_pdu = QComboBox()
        self.combo_chain_canif_pdu.setEditable(True)
        ch.addWidget(self.combo_chain_canif_pdu, 1)

        self.wire_chain_btn = QPushButton("一键补全 PduR 安全链路")
        self.wire_chain_btn.setEnabled(False)
        self.wire_chain_btn.clicked.connect(self._on_wire_chain)
        ch.addWidget(self.wire_chain_btn)
        layout.addWidget(self.chain_box)

    def reload(self) -> None:
        loaded = self.service.is_module_loaded("SecOC")
        self.empty_label.setVisible(not loaded)
        self.global_box.setEnabled(loaded)
        self.table.setEnabled(loaded)
        self.editor_box.setEnabled(loaded)
        self.chain_box.setEnabled(loaded)

        if not loaded:
            self._all_rows = []
            self._visible_rows = []
            self.table.setRowCount(0)
            return

        pdu_opts = self.service.list_ecuc_pdu_options()
        _populate_combo(self.combo_auth_pdu, pdu_opts)
        _populate_combo(self.combo_secured_pdu, pdu_opts)
        _populate_combo(self.combo_csm_job, self.service.list_csm_job_options())

        com_opts = [(name, name) for name, _ in self.service.list_com_ipdu_options()]
        _populate_combo(self.combo_chain_com_ipdu, com_opts)
        canif_opts = [
            (r.canif_pdu_name, r.canif_pdu_name)
            for r in self.service.list_message_rows()
            if r.canif_pdu_name
        ]
        _populate_combo(self.combo_chain_canif_pdu, canif_opts)

        g = self.service.get_secoc_global_config()
        if g is not None:
            _set_editable_combo(self.combo_query_fv, g.query_freshness_value)
            self.chk_forced_pass.setChecked(bool(g.enable_forced_pass_override))
            self.chk_ignore_verify.setChecked(bool(g.ignore_verification_result))
            self.chk_use_tx_fv.setChecked(bool(g.use_get_tx_freshness))
            self.chk_use_rx_fv.setChecked(bool(g.use_get_rx_freshness))

        self._all_rows = self.service.list_secoc_pdu_rows()
        self._apply_filter()

    def _apply_filter(self) -> None:
        kw = self.search_edit.text().strip().lower()
        d_filt = self.dir_filter.currentText()
        self._visible_rows = [
            r
            for r in self._all_rows
            if (d_filt == "全部方向" or r.direction == d_filt)
            and (
                not kw
                or kw in r.name.lower()
                or kw in r.authentic_pdu_name.lower()
                or kw in r.secured_pdu_name.lower()
                or kw in r.csm_job_name.lower()
            )
        ]
        self._render_table()

    def _render_table(self) -> None:
        self.table.setRowCount(len(self._visible_rows))
        for row_idx, r in enumerate(self._visible_rows):
            fv_txt = f"{r.freshness_value_id} / {r.freshness_value_length}b / {r.freshness_value_tx_length}b"
            mac_txt = f"{r.auth_info_tx_length}b / H:{r.auth_pdu_header_length}B"
            sec_mode = "分离(Collection)" if r.is_split_collection else "合并"
            sec_txt = f"{r.secured_pdu_name or '-'} ({sec_mode})"
            if r.crypto_pdu_name:
                sec_txt += f" + {r.crypto_pdu_name}"
            chain_txt = "完整" if r.pdur_chain_complete else "不完整"
            status_txt = "有异常" if r.has_issue else "正常"

            self.table.setItem(row_idx, 0, _ro_item(r.name, bold=True))
            self.table.setItem(row_idx, 1, _ro_item(r.direction))
            self.table.setItem(row_idx, 2, _ro_item(str(r.data_id) if r.data_id is not None else "-"))
            self.table.setItem(row_idx, 3, _ro_item(fv_txt))
            self.table.setItem(row_idx, 4, _ro_item(mac_txt))
            self.table.setItem(row_idx, 5, _ro_item(r.authentic_pdu_name or "-"))
            self.table.setItem(row_idx, 6, _ro_item(sec_txt))
            self.table.setItem(row_idx, 7, _ro_item(r.csm_job_name or "-"))
            self.table.setItem(
                row_idx,
                8,
                _ro_item(chain_txt, color=_OK_COLOR if r.pdur_chain_complete else _WARN_COLOR),
            )
            self.table.setItem(
                row_idx,
                9,
                _ro_item(status_txt, color=_ERROR_COLOR if r.has_issue else _OK_COLOR, bold=r.has_issue),
            )

        self.delete_btn.setEnabled(False)
        self.locate_btn.setEnabled(False)
        self.btn_update.setEnabled(False)
        self.wire_chain_btn.setEnabled(False)

    def _selected_row(self) -> Optional[SecOCPduRow]:
        row = self.table.currentRow()
        if 0 <= row < len(self._visible_rows):
            return self._visible_rows[row]
        return None

    def _on_selection_changed(self) -> None:
        r = self._selected_row()
        has_sel = r is not None
        self.delete_btn.setEnabled(has_sel)
        self.locate_btn.setEnabled(has_sel and bool(r and r.container_path))
        self.btn_update.setEnabled(has_sel)
        self.wire_chain_btn.setEnabled(has_sel and self.service.is_module_loaded("PduR"))
        if r is None:
            return

        self.edit_name.setText(r.name)
        idx_dir = self.combo_direction.findText(r.direction)
        if idx_dir >= 0:
            self.combo_direction.setCurrentIndex(idx_dir)
        if r.data_id is not None:
            self.spin_data_id.setValue(r.data_id)
        if r.freshness_value_id is not None:
            self.spin_fv_id.setValue(r.freshness_value_id)
        if r.freshness_value_length is not None:
            self.spin_fv_len.setValue(r.freshness_value_length)
        if r.freshness_value_tx_length is not None:
            self.spin_fv_tx_len.setValue(r.freshness_value_tx_length)
        if r.auth_info_tx_length is not None:
            self.spin_auth_tx_len.setValue(r.auth_info_tx_length)
        self.spin_header_len.setValue(r.auth_pdu_header_length)
        _set_editable_combo(self.combo_auth_pdu, r.authentic_pdu_ref or r.authentic_pdu_name)
        _set_editable_combo(self.combo_secured_pdu, r.secured_pdu_ref or r.secured_pdu_name)
        _set_editable_combo(self.combo_csm_job, r.csm_job_ref or r.csm_job_name)
        _set_editable_combo(self.combo_pdu_processing, r.pdu_processing)
        if r.verification_propagation:
            _set_editable_combo(self.combo_verify_prop, r.verification_propagation)

    def _on_apply_global(self) -> None:
        try:
            self.service.update_secoc_global_config(
                query_freshness_value=self.combo_query_fv.currentText(),
                enable_forced_pass_override=self.chk_forced_pass.isChecked(),
                ignore_verification_result=self.chk_ignore_verify.isChecked(),
                use_get_tx_freshness=self.chk_use_tx_fv.isChecked(),
                use_get_rx_freshness=self.chk_use_rx_fv.isChecked(),
            )
        except (PreLockedError, Exception) as exc:
            QMessageBox.warning(self, "应用 SecOC 全局配置失败", str(exc))
            return
        self.changed.emit()
        self.reload()

    def _on_add(self) -> None:
        try:
            self.service.add_secoc_pdu_processing(
                name=self.edit_name.text().strip(),
                direction=self.combo_direction.currentText(),
                data_id=self.spin_data_id.value(),
                freshness_value_id=self.spin_fv_id.value(),
                freshness_value_length=self.spin_fv_len.value(),
                freshness_value_tx_length=self.spin_fv_tx_len.value(),
                auth_info_tx_length=self.spin_auth_tx_len.value(),
                auth_pdu_header_length=self.spin_header_len.value(),
                authentic_pdu_ref=(self.combo_auth_pdu.currentData() or self.combo_auth_pdu.currentText().strip()),
                secured_pdu_ref=(self.combo_secured_pdu.currentData() or self.combo_secured_pdu.currentText().strip()),
                csm_job_ref=(self.combo_csm_job.currentData() or self.combo_csm_job.currentText().strip()),
                pdu_processing=self.combo_pdu_processing.currentText(),
                verification_propagation=self.combo_verify_prop.currentText(),
            )
        except (PreLockedError, Exception) as exc:
            QMessageBox.warning(self, "新建 SecOC 处理项失败", str(exc))
            return
        self.changed.emit()
        self.reload()

    def _on_update(self) -> None:
        r = self._selected_row()
        if r is None:
            return
        try:
            self.service.update_secoc_pdu_processing(
                r.name,
                data_id=self.spin_data_id.value(),
                freshness_value_id=self.spin_fv_id.value(),
                freshness_value_length=self.spin_fv_len.value(),
                freshness_value_tx_length=self.spin_fv_tx_len.value(),
                auth_info_tx_length=self.spin_auth_tx_len.value(),
                auth_pdu_header_length=self.spin_header_len.value(),
                authentic_pdu_ref=(self.combo_auth_pdu.currentData() or self.combo_auth_pdu.currentText().strip()),
                secured_pdu_ref=(self.combo_secured_pdu.currentData() or self.combo_secured_pdu.currentText().strip()),
                csm_job_ref=(self.combo_csm_job.currentData() or self.combo_csm_job.currentText().strip()),
                pdu_processing=self.combo_pdu_processing.currentText(),
                verification_propagation=self.combo_verify_prop.currentText(),
            )
        except (PreLockedError, Exception) as exc:
            QMessageBox.warning(self, "更新 SecOC 处理项失败", str(exc))
            return
        self.changed.emit()
        self.reload()

    def _on_delete(self) -> None:
        r = self._selected_row()
        if r is None:
            return
        try:
            self.service.delete_secoc_pdu_processing(r.name)
        except (PreLockedError, Exception) as exc:
            QMessageBox.warning(self, "删除 SecOC 处理项失败", str(exc))
            return
        self.changed.emit()
        self.reload()

    def _on_wire_chain(self) -> None:
        from PySide6.QtWidgets import QDialog

        from .auto_fix_confirm_dialog import AutoFixConfirmDialog, AutoFixItem

        r = self._selected_row()
        if r is None:
            return
        com_name = (self.combo_chain_com_ipdu.currentData() or self.combo_chain_com_ipdu.currentText()).strip()
        canif_name = (self.combo_chain_canif_pdu.currentData() or self.combo_chain_canif_pdu.currentText()).strip()
        resolved_com = com_name or (r.authentic_pdu_name or f"{r.name}_Auth")
        resolved_canif = canif_name or (r.secured_pdu_name or f"{r.name}_Sec")

        plan_lines = [
            f"为 SecOC 条目 '{r.name}' ({r.direction}) 建立/更新 5 层安全路由链路：",
            f"• 上层 ComIPdu：{resolved_com}",
            f"• Authentic PDU：{r.authentic_pdu_name or '(自动派生)'}",
            f"• Secured PDU：{r.secured_pdu_name or '(自动派生)'}",
            f"• 下层 CanIf PDU：{resolved_canif}",
            "• 自动补齐/更新两段 PduR 路由路径（Com ↔ PduR ↔ SecOC ↔ PduR ↔ CanIf）并配平 Secured EcuC PduLength。",
        ]
        item = AutoFixItem(
            item_id=f"secoc:wire_chain:{r.name}",
            title=f"一键补全 PduR 安全链路 ({r.name})",
            severity="warning",
            code="SECOC_PDUR_CHAIN_INCOMPLETE",
            module_name="SecOC, PduR, Com, CanIf, EcuC",
            location=r.container_path or f"/SecOC/{r.name}",
            cause=f"SecOC 条目 '{r.name}' ({r.direction}) 需要将 Com、PduR、SecOC、CanIf 与 EcuC 串联成完整的双段安全路由链路。",
            plan="\n".join(plan_lines),
            risk_note="将跨 SecOC / PduR / Com / CanIf / EcuC 修改内存配置，点击工作台「确定」提交到撤销栈（Ctrl+Z 可回退），点「取消」或「恢复」可回滚；受 Pre-Compile 锁保护的参数将被跳过。",
        )
        dialog = AutoFixConfirmDialog([item], batch=False, parent=self)
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return

        try:
            self.service.wire_secoc_pdur_chain(
                r.name,
                com_ipdu_name=resolved_com,
                canif_pdu_name=resolved_canif,
            )
        except (PreLockedError, Exception) as exc:
            QMessageBox.warning(self, "补全 SecOC PduR 链路失败", str(exc))
            return
        self.changed.emit()
        self.reload()

    def _on_locate(self) -> None:
        r = self._selected_row()
        if r and r.container_path:
            self.locate_requested.emit("SecOC", r.container_path)

    def focus_container(self, container_path: str) -> None:
        if not container_path:
            return
        for row_idx, r in enumerate(self._visible_rows):
            if r.container_path and (container_path == r.container_path or container_path.startswith(r.container_path + "/")):
                self.table.selectRow(row_idx)
                return


# ----------------------------------------------------------------------
# Tab 9: Container holding IpduM & SecOC sub-tabs
# ----------------------------------------------------------------------


class IpduMSecOcTab(QWidget):
    """Tab 9 hosting :class:`IpduMWidget` and :class:`SecOCWidget`."""

    changed = Signal()
    config_changed = Signal()
    locate_requested = Signal(str, str)
    navigate_requested = Signal(str)

    def __init__(self, service: CommunicationWorkbenchService, parent: Optional[QWidget] = None):
        super().__init__(parent)
        self.service = service
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)

        self.sub_tabs = QTabWidget()
        self.ipdum_widget = IpduMWidget(service)
        self.secoc_widget = SecOCWidget(service)

        self.ipdum_widget.changed.connect(self._on_child_changed)
        self.ipdum_widget.locate_requested.connect(self._on_child_locate)
        self.secoc_widget.changed.connect(self._on_child_changed)
        self.secoc_widget.locate_requested.connect(self._on_child_locate)

        self.sub_tabs.addTab(self.ipdum_widget, "IpduM 多路复用")
        self.sub_tabs.addTab(self.secoc_widget, "SecOC 安全通信")
        layout.addWidget(self.sub_tabs)

    def _on_child_changed(self) -> None:
        self.changed.emit()
        self.config_changed.emit()

    def _on_child_locate(self, module_name: str, container_path: str) -> None:
        self.locate_requested.emit(module_name, container_path)
        self.navigate_requested.emit(container_path)

    def show_ipdum_subtab(self) -> None:
        self.sub_tabs.setCurrentIndex(0)

    def show_secoc_subtab(self) -> None:
        self.sub_tabs.setCurrentIndex(1)

    def reload(self) -> None:
        self.ipdum_widget.reload()
        self.secoc_widget.reload()

    def focus_container(self, container_path: str) -> None:
        if not container_path:
            return
        if "/SecOC" in container_path or container_path.startswith("SecOC"):
            self.show_secoc_subtab()
            self.secoc_widget.focus_container(container_path)
        else:
            self.show_ipdum_subtab()
            self.ipdum_widget.focus_container(container_path)
