"""
Chip Definition Designer Dialog

A graphical interface for semiconductor chip engineers and ECU integrators
to author, edit, clone, validate, and export MCU chip hardware definitions.
"""
import copy
import re
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List, Optional, Set, Tuple
import logging

from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QFormLayout, QLineEdit,
    QTextEdit, QLabel, QGroupBox, QWidget, QComboBox, QPushButton,
    QSpinBox, QTabWidget, QTableWidget, QTableWidgetItem,
    QHeaderView, QMessageBox, QFileDialog, QSplitter, QAbstractItemView,
    QTableView, QCheckBox, QDialogButtonBox, QScrollArea
)
from PySide6.QtCore import (
    Qt, Signal, QAbstractTableModel, QModelIndex, QSortFilterProxyModel,
    QRegularExpression
)
from PySide6.QtGui import QFont, QGuiApplication, QBrush, QColor

from ...core.hardware.chip_database import (
    ChipDatabase, ChipDefinition, PortPinDef
)
from ...core.hardware.pinout_importer import PinoutTableImporter
from ...core.hardware.chip_exporter import ChipDefinitionExporter, chip_checksum
from ...core.hardware.chip_repair import (
    TO_FILL_IN, ChipFileChanged, RepairRecord, drop_filled_marks, mark_to_fill_in, save_repaired_chip,
)
from ...core.hardware.chip_completeness import unconfirmed_marks
from ...core.hardware.ecu_resource_data import (
    EcuResources, count_placeholders, describe_ecu_resources, flatten_ecu_resources,
)
from ...core.hardware.ecu_resource_data import parse_selectors
from ...core.hardware.ecu_resource_diagnostics import (
    check_consistency, peripherals_from_ecu, pin_table_differences, ports_from_ecu,
    sync_derived_fields_from_ecu, typed_field_differences, typed_fields_from_ecu,
)
from .ecu_resource_editor import EcuResourceEditor
from .memory_region_editor import MemoryRegionEditor
from .peripheral_editor import PeripheralEditor
from ...core.hardware.mapping_rule import rule_resource_requirements

logger = logging.getLogger(__name__)

# Shown above the .properties preview of a chip that has no ECU resources
FALLBACK_NOTE = (
    "# 兜底推导，非权威数据: 本芯片没有 ECU 资源 (ecu_resources)，下列值由设计器字段推导或写死，\n"
    "# 可能与真实芯片不符。请在 \"4. ECU 资源\" 页导入或填写后再导出。\n"
)

ALL_PORTS_LABEL = "全部端口 (All Ports)"
VALID_DIRECTIONS = ("INPUT", "OUTPUT", "INOUT")
# Chip name doubles as the YAML file name: no path separators or leading dots.
CHIP_NAME_PATTERN = re.compile(r'^[A-Za-z0-9][A-Za-z0-9_.\-]*$')
_MODE_TOKEN = re.compile(r'^(\d+)\s*[:=]\s*(.+)$')
# Basic chip data under metadata: (field, label)
BASIC_FIELDS = (
    ("cpu_frequency", "主频 (CPU Frequency, Hz)"),
    ("flash_size", "Flash 容量 (Flash Size)"),
    ("ram_size", "RAM 容量 (RAM Size)"),
)
_SIZE = re.compile(r'^\d+(\.\d+)?\s*(B|KB|MB|GB)$', re.IGNORECASE)


def format_pin_functions(pin: PortPinDef) -> str:
    """Render functions for editing: '0:GPIO, 2:CAN0_TX' when mode numbers are known"""
    if pin.alt_modes:
        return ", ".join(f"{m}:{pin.alt_modes[m]}" for m in sorted(pin.alt_modes))
    return ", ".join(pin.alternate_functions)


def parse_pin_functions(text: str) -> Tuple[List[str], Dict[int, str]]:
    """Inverse of format_pin_functions -> (flat function list, mode number map)"""
    afs: List[str] = []
    modes: Dict[int, str] = {}
    for token in (t.strip() for t in text.split(",")):
        if not token:
            continue
        m = _MODE_TOKEN.match(token)
        if m:
            value = m.group(2).strip()
            modes[int(m.group(1))] = value
            names = [n.strip() for n in value.split("/") if n.strip()]
        else:
            names = [token]
        for name in names:
            if name not in afs:
                afs.append(name)
    return afs or ["GPIO"], modes


class PinTableModel(QAbstractTableModel):
    """Editable model over a flat list of PortPinDef; edits apply to the pins directly"""

    COL_PORT, COL_PIN, COL_NAME, COL_DIR, COL_FUNCS = range(5)
    HEADERS = [
        "端口 (Port)", "引脚号 (Pin)", "引脚名称 (Name)", "默认方向 (Direction)",
        "复用功能 (Functions, 逗号分隔; 模式号写作 2:CAN0_TX)"
    ]

    def __init__(self, parent=None):
        super().__init__(parent)
        self._pins: List[PortPinDef] = []
        self._duplicates: Set[Tuple[str, int]] = set()

    # --- Qt model API -------------------------------------------------
    def rowCount(self, parent=QModelIndex()):
        return 0 if parent.isValid() else len(self._pins)

    def columnCount(self, parent=QModelIndex()):
        return 0 if parent.isValid() else len(self.HEADERS)

    def headerData(self, section, orientation, role=Qt.DisplayRole):
        if role == Qt.DisplayRole and orientation == Qt.Horizontal:
            return self.HEADERS[section]
        return None

    def flags(self, index):
        if not index.isValid():
            return Qt.NoItemFlags
        return Qt.ItemIsSelectable | Qt.ItemIsEnabled | Qt.ItemIsEditable

    def data(self, index, role=Qt.DisplayRole):
        if not index.isValid():
            return None
        pin = self._pins[index.row()]
        col = index.column()
        if role in (Qt.DisplayRole, Qt.EditRole):
            if col == self.COL_PORT:
                return pin.port
            if col == self.COL_PIN:
                return pin.pin if role == Qt.EditRole else str(pin.pin)
            if col == self.COL_NAME:
                return pin.name
            if col == self.COL_DIR:
                return pin.default_direction
            if col == self.COL_FUNCS:
                return format_pin_functions(pin)
        if role == Qt.BackgroundRole and (pin.port, pin.pin) in self._duplicates:
            return QBrush(QColor("#f8d7da"))
        if role == Qt.ToolTipRole and (pin.port, pin.pin) in self._duplicates:
            return f"重复引脚: {pin.port} / {pin.pin}"
        return None

    def setData(self, index, value, role=Qt.EditRole):
        if role != Qt.EditRole or not index.isValid():
            return False
        pin = self._pins[index.row()]
        col = index.column()
        text = str(value).strip()
        if col == self.COL_PORT:
            if not text:
                return False
            pin.port = text
        elif col == self.COL_PIN:
            try:
                pin_id = int(text)
            except ValueError:
                return False
            if pin_id < 0:
                return False
            pin.pin = pin_id
        elif col == self.COL_NAME:
            if not text:
                return False
            pin.name = text
        elif col == self.COL_DIR:
            direction = text.upper()
            if direction not in VALID_DIRECTIONS:
                return False
            pin.default_direction = direction
        elif col == self.COL_FUNCS:
            pin.alternate_functions, pin.alt_modes = parse_pin_functions(text)
        else:
            return False
        self.dataChanged.emit(index, index, [role])
        if col in (self.COL_PORT, self.COL_PIN):
            self._update_duplicates()
        return True

    # --- Convenience API ----------------------------------------------
    def set_pins(self, pins: List[PortPinDef]):
        self.beginResetModel()
        self._pins = sorted(copy.deepcopy(pins), key=lambda p: (p.port, p.pin))
        self.endResetModel()
        self._update_duplicates()

    def add_pin(self, pin: PortPinDef) -> int:
        row = len(self._pins)
        self.beginInsertRows(QModelIndex(), row, row)
        self._pins.append(pin)
        self.endInsertRows()
        self._update_duplicates()
        return row

    def remove_rows(self, rows: List[int]):
        valid_rows = sorted({r for r in rows if 0 <= r < len(self._pins)}, reverse=True)
        if not valid_rows:
            return
        if len(valid_rows) > 1:
            self.beginResetModel()
            for row in valid_rows:
                del self._pins[row]
            self.endResetModel()
        else:
            row = valid_rows[0]
            self.beginRemoveRows(QModelIndex(), row, row)
            del self._pins[row]
            self.endRemoveRows()
        self._update_duplicates()

    def pins(self) -> List[PortPinDef]:
        return self._pins

    def ports_dict(self) -> Dict[str, List[PortPinDef]]:
        """Pins grouped by port, sorted by port then pin (deterministic output)"""
        result: Dict[str, List[PortPinDef]] = {}
        for p in sorted(self._pins, key=lambda x: (x.port, x.pin)):
            result.setdefault(p.port, []).append(p)
        return result

    def duplicates(self) -> Set[Tuple[str, int]]:
        return set(self._duplicates)

    def _update_duplicates(self):
        counts = Counter((p.port, p.pin) for p in self._pins)
        new_dups = {k for k, n in counts.items() if n > 1}
        if new_dups != self._duplicates:
            self._duplicates = new_dups
            if self._pins:
                self.dataChanged.emit(
                    self.index(0, 0), self.index(len(self._pins) - 1, self.columnCount() - 1),
                    [Qt.BackgroundRole, Qt.ToolTipRole]
                )


class ChipDefinitionDesignerDialog(QDialog):
    """Graphical designer for MCU chip hardware resource definitions"""

    chip_saved = Signal(str)  # Emits chip_name when successfully saved

    def __init__(self, chip_database: Optional[ChipDatabase] = None, initial_chip: Optional[str] = None,
                 parent=None, project=None):
        super().__init__(parent)
        # Project the designer was opened from (None when opened on its own): the
        # needed-keys guide can scan the modules loaded in it
        self._project = project
        self.chip_database = chip_database or ChipDatabase(self._get_default_data_dir())
        self.exporter = ChipDefinitionExporter()
        self.importer = PinoutTableImporter()

        # Chip the editor was loaded from: carries data the UI does not edit
        # (intc_sources, metadata) so a save never silently drops it.
        self._base_chip: Optional[ChipDefinition] = None
        # Name of the chip whose file is being edited (None for new / cloned chips)
        self._editing_name: Optional[str] = None
        self._last_saved_chip: Optional[str] = None
        self._library_mutated: bool = False
        # Checksum of the editor content right after loading/saving (unsaved edits differ)
        self._loaded_checksum: Optional[str] = None
        # ECU resources (ecu:get/ecu:list data) and their version: not edited
        # field by field; filled by "Import properties" or loaded with the chip.
        self._ecu_resources: EcuResources = {}
        self._resource_version: str = ""
        self._confirmed_marks: Set[str] = set()

        self.setWindowTitle("Chip Definition Designer - 芯片定义设计器")
        self.resize(920, 700)
        self.setMinimumWidth(800)
        self.setMinimumHeight(600)

        self._setup_ui()
        self._populate_clone_dropdown()

        if not (initial_chip and self._load_chip_by_name(initial_chip)):
            self._init_default_fields()

    @property
    def current_ports(self) -> Dict[str, List[PortPinDef]]:
        """Current pins grouped by port (live objects from the pin model)"""
        return self.pin_model.ports_dict()

    def _get_default_data_dir(self) -> Path:
        """Default data/chips directory inside the package"""
        pkg_dir = Path(__file__).resolve().parent.parent.parent
        return pkg_dir / "data" / "chips"

    def _get_save_dir(self) -> Path:
        """Save next to the database's own files so a reload finds the chip"""
        return self.chip_database.data_dir or self._get_default_data_dir()

    def _setup_ui(self):
        """Construct multi-tab UI"""
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(12, 12, 12, 12)
        main_layout.setSpacing(10)

        # Top bar: Chip library management (Open / Clone / Delete / Repair)
        clone_bar = QGroupBox("芯片库管理 (Chip Library)")
        clone_layout = QHBoxLayout(clone_bar)
        clone_layout.setContentsMargins(10, 6, 10, 6)

        clone_layout.addWidget(QLabel("选择芯片 (Chip):"))
        self.clone_combo = QComboBox()
        self.clone_combo.setMinimumWidth(220)
        clone_layout.addWidget(self.clone_combo)

        self.open_btn = QPushButton("📂 打开编辑 (Open)")
        self.open_btn.setToolTip("直接载入所选芯片进行原地编辑（保存时保留版本与历史记录）")
        self.open_btn.clicked.connect(self._on_open_clicked)
        clone_layout.addWidget(self.open_btn)

        clone_btn = QPushButton("📋 克隆为新芯片 (Clone)")
        clone_btn.setToolTip("以所选芯片为模板创建新芯片副本")
        clone_btn.clicked.connect(self._on_clone_clicked)
        clone_layout.addWidget(clone_btn)

        self.delete_chip_btn = QPushButton("🗑 删除芯片 (Delete)")
        self.delete_chip_btn.setToolTip("从芯片库中删除所选芯片 YAML")
        self.delete_chip_btn.clicked.connect(self._on_delete_chip_clicked)
        clone_layout.addWidget(self.delete_chip_btn)
        clone_layout.addStretch()

        self.sync_all_btn = QPushButton("🔄 从 ECU 同步全部")
        self.sync_all_btn.setToolTip("以 ECU 资源为单一权威源，一键同步 CPU 核数、外设实例与引脚复用表")
        self.sync_all_btn.clicked.connect(self._on_sync_all_from_ecu_clicked)
        clone_layout.addWidget(self.sync_all_btn)

        self.batch_confirm_btn = QPushButton("✓ 批量确认待确认项…")
        self.batch_confirm_btn.setToolTip("在设计器内直接勾选并清除已核对的待确认标记 (unconfirmed)")
        self.batch_confirm_btn.clicked.connect(self._on_batch_confirm_clicked)
        clone_layout.addWidget(self.batch_confirm_btn)

        self.history_btn = QPushButton("📜 修改历史")
        self.history_btn.setToolTip("查看当前芯片在 history/<芯片>.yaml 中的版本与修改记录")
        self.history_btn.setEnabled(False)
        self.history_btn.clicked.connect(self._on_history_clicked)
        clone_layout.addWidget(self.history_btn)

        self.repair_btn = QPushButton("🔧 修复此芯片…")
        self.repair_btn.setToolTip("用厂商 .properties、插件所需键修复正在编辑的芯片，处理待确认项，并留下修改记录")
        self.repair_btn.setEnabled(False)
        self.repair_btn.clicked.connect(self._on_repair_clicked)
        clone_layout.addWidget(self.repair_btn)

        main_layout.addWidget(clone_bar)

        # Which copy is edited, when the project uses a differing copy of its own
        self.copy_notice_label = QLabel()
        self.copy_notice_label.setWordWrap(True)
        self.copy_notice_label.setStyleSheet("color: #8a4b00;")
        self.copy_notice_label.setVisible(False)
        main_layout.addWidget(self.copy_notice_label)

        # Tabs (ordered logically: Basic -> Peripherals -> Pinout -> ECU -> Memory -> Preview)
        self.tabs = QTabWidget()
        self.tabs.currentChanged.connect(self._on_tab_changed)
        main_layout.addWidget(self.tabs, 1)

        self._setup_basic_tab()
        self._setup_peripherals_tab()
        self._setup_pinout_tab()
        self._setup_ecu_tab()
        self._setup_memory_tab()
        self._setup_preview_tab()

        # Bottom Button Bar
        bottom_bar = QHBoxLayout()
        bottom_bar.setContentsMargins(0, 4, 0, 0)

        self.status_label = QLabel("就绪")
        self.status_label.setStyleSheet("color: #666; font-size: 12px;")
        bottom_bar.addWidget(self.status_label)
        bottom_bar.addStretch()

        save_btn = QPushButton("💾 保存到芯片库 (Save to Database)")
        save_btn.setStyleSheet("font-weight: bold; padding: 6px 14px;")
        save_btn.clicked.connect(self._on_save_clicked)
        bottom_bar.addWidget(save_btn)

        close_btn = QPushButton("关闭 (Close)")
        close_btn.clicked.connect(self.reject)
        bottom_bar.addWidget(close_btn)

        main_layout.addLayout(bottom_bar)

    def _setup_basic_tab(self):
        """Tab 1: Basic Chip Metadata"""
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setContentsMargins(14, 14, 14, 14)

        form_group = QGroupBox("芯片基本规格 (Basic Specifications)")
        form = QFormLayout(form_group)
        form.setLabelAlignment(Qt.AlignRight)
        form.setFieldGrowthPolicy(QFormLayout.ExpandingFieldsGrow)
        form.setHorizontalSpacing(12)
        form.setVerticalSpacing(10)

        self.name_edit = QLineEdit()
        self.name_edit.setPlaceholderText("例: THA610X_LFBGA180 (字母/数字/_ . -)")
        form.addRow("芯片型号 (Name)*:", self.name_edit)

        self.family_edit = QLineEdit()
        self.family_edit.setPlaceholderText("例: THA6")
        form.addRow("芯片系列 (Family):", self.family_edit)

        self.package_edit = QLineEdit()
        self.package_edit.setPlaceholderText("例: LFBGA180, LQFP176, BGA516")
        form.addRow("封装规格 (Package):", self.package_edit)

        self.derivative_uuid_edit = QLineEdit()
        self.derivative_uuid_edit.setPlaceholderText("可选，例: B632B9EE-F23D-43CD-9C54-542178A058D9（DaVinci Derivative UUID）")
        form.addRow("DaVinci 衍生 UUID:", self.derivative_uuid_edit)

        # CPU core specs (persisted under metadata['cores'])
        self.core_count_spin = QSpinBox()
        self.core_count_spin.setRange(1, 16)
        self.core_count_spin.setValue(2)
        self.core_count_spin.valueChanged.connect(self._update_core_defaults)
        form.addRow("CPU 核数 (Core Count):", self.core_count_spin)

        self.avail_cores_edit = QLineEdit("CORE0, CORE1")
        form.addRow("可用核心列表 (Cores):", self.avail_cores_edit)

        self.master_core_edit = QLineEdit("CORE0")
        form.addRow("主核 (Master Core):", self.master_core_edit)

        # Basic data: left empty when unknown (marked 待填写 on save), never invented
        self.basic_edits: Dict[str, QLineEdit] = {}
        self.basic_mark_labels: Dict[str, QLabel] = {}
        for field, label in BASIC_FIELDS:
            row = QHBoxLayout()
            edit = QLineEdit()
            edit.setPlaceholderText("例: 300000000" if field == "cpu_frequency" else "例: 4MB, 512KB")
            row.addWidget(edit, 1)
            mark = QLabel()
            mark.setStyleSheet("color: #8a4b00;")
            mark.setVisible(False)
            row.addWidget(mark)
            form.addRow(f"{label}:", row)
            self.basic_edits[field] = edit
            self.basic_mark_labels[field] = mark

        self.desc_edit = QTextEdit()
        self.desc_edit.setMaximumHeight(80)
        self.desc_edit.setPlaceholderText("可选描述，例如: Entry level automotive MCU")
        form.addRow("描述 (Description):", self.desc_edit)

        layout.addWidget(form_group)

        # Where the typed core fields disagree with the ECU resources (which prevail)
        diff_row = QHBoxLayout()
        self.typed_diff_label = QLabel()
        self.typed_diff_label.setWordWrap(True)
        self.typed_diff_label.setStyleSheet("color: #8a4b00;")
        diff_row.addWidget(self.typed_diff_label, 1)
        self.typed_diff_btn = QPushButton("用 ECU 资源覆盖表单")
        self.typed_diff_btn.setToolTip("ECU 资源是模板实际读取的数据；把核数、可用核、主核改成 ECU 资源里的值")
        self.typed_diff_btn.clicked.connect(self._overwrite_typed_fields_from_ecu)
        diff_row.addWidget(self.typed_diff_btn)
        layout.addLayout(diff_row)

        # Chip selectors: value of each module's selector parameter for this chip
        sel_group = QGroupBox("芯片选择器 (Selectors)：本芯片在各模块选择器参数上的取值")
        sel_layout = QVBoxLayout(sel_group)
        sel_hint = QLabel("例：Resource.ResourceSubderivative → THA6412_BGA516；"
                          "Os.OsResourceSubderivative → Os_THA6412。新芯片无需修改模块定义文件即可被选择。")
        sel_hint.setWordWrap(True)
        sel_layout.addWidget(sel_hint)
        self.selectors_table = QTableWidget(0, 2)
        self.selectors_table.setHorizontalHeaderLabels(["模块.参数 (Module.Parameter)", "取值 (Value)"])
        self.selectors_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.selectors_table.setMaximumHeight(130)
        sel_layout.addWidget(self.selectors_table)
        sel_buttons = QHBoxLayout()
        add_sel = QPushButton("增加一行")
        add_sel.clicked.connect(lambda: self.selectors_table.insertRow(self.selectors_table.rowCount()))
        sel_buttons.addWidget(add_sel)
        del_sel = QPushButton("删除所选行")
        del_sel.clicked.connect(self._remove_selector_rows)
        sel_buttons.addWidget(del_sel)
        sel_buttons.addStretch()
        sel_layout.addLayout(sel_buttons)
        layout.addWidget(sel_group)

        layout.addStretch()
        self._basic_tab = tab
        self.tabs.addTab(tab, "1. 基础信息 (Basic Info)")

    # --- selectors ------------------------------------------------------------

    def _set_selectors(self, selectors: Dict[str, str]):
        self.selectors_table.setRowCount(0)
        for key in sorted(selectors):
            row = self.selectors_table.rowCount()
            self.selectors_table.insertRow(row)
            self.selectors_table.setItem(row, 0, QTableWidgetItem(key))
            self.selectors_table.setItem(row, 1, QTableWidgetItem(selectors[key]))

    def _remove_selector_rows(self):
        for row in sorted({i.row() for i in self.selectors_table.selectedItems()}, reverse=True):
            self.selectors_table.removeRow(row)

    def _selectors_from_table(self) -> Dict[str, str]:
        """The selectors entered in the table; raises ValueError naming a bad row."""
        raw = {}
        for row in range(self.selectors_table.rowCount()):
            key_item, value_item = self.selectors_table.item(row, 0), self.selectors_table.item(row, 1)
            key = key_item.text().strip() if key_item else ""
            value = value_item.text().strip() if value_item else ""
            if not key and not value:
                continue
            if key in raw:
                raise ValueError(f"selectors: '{key}' appears twice")
            raw[key] = value
        return parse_selectors(raw)

    # --- typed fields vs ECU resources ------------------------------------------

    def _refresh_typed_differences(self):
        if not hasattr(self, "pin_model") or not hasattr(self, "ecu_editor"):
            return []       # tab change signals fire while the tabs are still being built
        messages = typed_field_differences(self._build_current_chip())
        self.typed_diff_label.setText("\n".join(messages))
        self.typed_diff_btn.setEnabled(bool(messages))
        return messages

    def _overwrite_typed_fields_from_ecu(self):
        values = typed_fields_from_ecu(self._build_current_chip())
        if "count" in values and isinstance(values["count"], int):
            self.core_count_spin.blockSignals(True)
            self.core_count_spin.setValue(values["count"])
            self.core_count_spin.blockSignals(False)
        if "available" in values:
            self.avail_cores_edit.setText(", ".join(values["available"]))
        if "master" in values:
            self.master_core_edit.setText(values["master"])
        self._refresh_typed_differences()

    def _setup_peripherals_tab(self):
        """Tab 2: peripheral instances of any type (chip YAML "resources")"""
        self.peripheral_editor = PeripheralEditor(requirements=rule_resource_requirements())
        self.peripheral_editor.sync_from_ecu_requested.connect(self._sync_peripherals_from_ecu)
        self._peripherals_tab = self.peripheral_editor
        self.tabs.addTab(self.peripheral_editor, "2. 外设 (Peripherals)")

    def _sync_peripherals_from_ecu(self):
        """Derive peripheral instances from the current ECU resources and merge into editor"""
        derived = peripherals_from_ecu(self._ecu_resources)
        if not derived:
            QMessageBox.information(
                self, "无可用推导数据",
                "当前芯片尚未加载 ECU 资源（或 ECU 资源中不包含 Can/Adc/Spi/Eth/Wdg/Mcu/Gpt/Lin/Intc 等外设信息）。\n"
                "请先在“4. ECU 资源”页导入 .properties 文件或填写相关键值。"
            )
            return
        current = self.peripheral_editor.resources()

        def _key(instances):
            return [(r.resource_id, r.properties) for r in instances]

        replaced = [t for t, lst in derived.items()
                    if current.get(t) and _key(current[t]) != _key(lst)]
        if replaced:
            lines = "\n".join(f"  • {t}: {len(current[t])} 个实例 → {len(derived[t])} 个实例"
                              for t in replaced)
            reply = QMessageBox.question(
                self, "替换已有外设",
                "以下外设类型的现有实例将被 ECU 资源推导结果整体替换，"
                f"手工修改的编号和属性会丢失：\n{lines}\n\n其他外设类型保持不变。是否继续？",
                QMessageBox.Yes | QMessageBox.No, QMessageBox.No,
            )
            if reply != QMessageBox.Yes:
                self.status_label.setText("已取消从 ECU 资源推导外设，外设实例未改动")
                return
        count = self.peripheral_editor.merge_resources(derived)
        types_str = ", ".join(f"{k}({len(v)})" for k, v in derived.items())
        self.status_label.setText(f"已从 ECU 资源同步 {len(derived)} 类共 {count} 个外设实例: {types_str}")
        QMessageBox.information(
            self, "外设同步完成",
            f"已根据 ECU 资源自动生成并更新 {len(derived)} 类（共 {count} 个）外设实例：\n{types_str}"
        )

    def _setup_pinout_tab(self):
        """Tab 3: Pinout & Multiplexing Matrix"""
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setContentsMargins(12, 12, 12, 12)

        toolbar = QHBoxLayout()
        import_btn = QPushButton("📂 从 Excel / CSV 导入引脚表 (Import...)")
        import_btn.setStyleSheet("font-weight: bold; background-color: #2b579a; color: white; padding: 5px 12px;")
        import_btn.clicked.connect(self._on_import_pinout_clicked)
        toolbar.addWidget(import_btn)

        add_pin_btn = QPushButton("➕ 添加引脚 (Add Pin)")
        add_pin_btn.clicked.connect(self._on_add_pin_clicked)
        toolbar.addWidget(add_pin_btn)

        del_pin_btn = QPushButton("➖ 删除选中 (Delete)")
        del_pin_btn.clicked.connect(self._on_delete_pin_clicked)
        toolbar.addWidget(del_pin_btn)

        derive_pins_btn = QPushButton("🔄 从 ECU 资源生成引脚表")
        derive_pins_btn.setToolTip("按 Port.AvailablePortsID、Port.Port<N>_AvailablePins 与 "
                                   "Input/OutputModesXDM<hex> 生成端口、引脚与复用功能")
        derive_pins_btn.clicked.connect(self._on_derive_pins_clicked)
        toolbar.addWidget(derive_pins_btn)

        toolbar.addSpacing(15)
        toolbar.addWidget(QLabel("端口过滤:"))
        self.port_filter_combo = QComboBox()
        self.port_filter_combo.addItem(ALL_PORTS_LABEL)
        self.port_filter_combo.currentTextChanged.connect(self._filter_pin_table)
        toolbar.addWidget(self.port_filter_combo)

        toolbar.addStretch()
        self.pin_stats_label = QLabel("共 0 个端口，0 个引脚")
        toolbar.addWidget(self.pin_stats_label)

        layout.addLayout(toolbar)

        # Pin table vs Port.AvailablePortsID: shown only, never blocks saving
        self.pin_warning_label = QLabel()
        self.pin_warning_label.setWordWrap(True)
        self.pin_warning_label.setStyleSheet("color: #8a4b00;")
        self.pin_warning_label.setVisible(False)
        layout.addWidget(self.pin_warning_label)

        # Model/View: edits go straight into the model, so filtering,
        # adding or deleting rows can never discard pending changes.
        self.pin_model = PinTableModel(self)
        self.pin_proxy = QSortFilterProxyModel(self)
        self.pin_proxy.setSourceModel(self.pin_model)
        self.pin_proxy.setFilterKeyColumn(PinTableModel.COL_PORT)

        self.pin_table = QTableView()
        self.pin_table.setModel(self.pin_proxy)
        header = self.pin_table.horizontalHeader()
        for col in range(PinTableModel.COL_FUNCS):
            header.setSectionResizeMode(col, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(PinTableModel.COL_FUNCS, QHeaderView.Stretch)
        self.pin_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.pin_table.verticalHeader().setVisible(False)

        for sig in (self.pin_model.dataChanged, self.pin_model.modelReset,
                    self.pin_model.rowsInserted, self.pin_model.rowsRemoved):
            sig.connect(self._on_pin_model_changed)

        layout.addWidget(self.pin_table, 1)
        self._pinout_tab = tab
        self.tabs.addTab(tab, "3. 引脚复用矩阵 (Pinout & Mux)")

    def _setup_ecu_tab(self):
        """Tab 4: ECU resources (every key of every module)"""
        self.ecu_editor = EcuResourceEditor()
        self.ecu_editor.set_context(self.chip_database, lambda: self.name_edit.text().strip(), self._project)
        self.ecu_editor.import_requested.connect(self._on_import_properties_clicked)
        self.ecu_editor.changed.connect(self._on_ecu_edited)
        self._ecu_tab = self.ecu_editor
        self.tabs.addTab(self.ecu_editor, "4. ECU 资源 (ECU Resources)")

    def _on_ecu_edited(self):
        self._ecu_resources = self.ecu_editor.resources()
        self._refresh_typed_differences()
        self._refresh_pin_warning()

    def _setup_memory_tab(self):
        """Tab 5: physical memory (the chip's memory_regions)"""
        self.memory_editor = MemoryRegionEditor()
        self.memory_editor.changed.connect(self._on_memory_edited)
        self.memory_editor.confirm_requested.connect(self._on_confirm_memory_clicked)
        self._memory_tab = self.memory_editor
        self.tabs.addTab(self.memory_editor, "5. 物理存储 (Memory)")
        self._memory_regions: List = []
        self._memory_note = ""
        self._memory_confirmed = False

    def _on_memory_edited(self):
        self._memory_regions = self.memory_editor.regions()
        imported_note = self.memory_editor.import_note()
        if imported_note:
            self._memory_note = imported_note
            self._memory_confirmed = False
            self._confirmed_marks.discard("memory_regions")
            self.memory_editor.set_unconfirmed_mark(self._memory_note)

    def _on_confirm_memory_clicked(self):
        """Clear the unconfirmed mark for memory_regions so saving records it as confirmed."""
        self.confirm_marks(["memory_regions"])
        self.status_label.setText("已标记物理存储为已确认（保存芯片后生效）")

    def _set_memory_regions(self, regions, unconfirmed_note: Optional[str] = None):
        """Replace the chip's memory regions everywhere they are shown."""
        self._memory_regions = copy.deepcopy(list(regions or []))
        self._memory_note = ""
        self._memory_confirmed = False
        self.memory_editor.set_regions(self._memory_regions)
        self.memory_editor.set_unconfirmed_mark(unconfirmed_note)

    def _set_ecu_resources(self, resources: EcuResources):
        """Replace the chip's ECU resources everywhere they are shown."""
        self._ecu_resources = resources
        self.ecu_editor.set_resources(resources)
        if hasattr(self, "ecu_preview"):
            self.ecu_preview.setPlainText(describe_ecu_resources(resources))
        self._refresh_pin_warning()

    def _setup_preview_tab(self):
        """Tab 6: Preview & Export"""
        tab = QWidget()
        layout = QVBoxLayout(tab)
        layout.setContentsMargins(12, 12, 12, 12)

        splitter = QSplitter(Qt.Horizontal)

        yaml_box = QGroupBox("YAML 芯片模型定义 (data/chips/*.yaml)")
        yaml_layout = QVBoxLayout(yaml_box)
        self.yaml_preview = QTextEdit()
        self.yaml_preview.setFont(QFont("Menlo, Monaco, Consolas, Courier New", 10))
        self.yaml_preview.setReadOnly(True)
        yaml_layout.addWidget(self.yaml_preview)

        yaml_copy_btn = QPushButton("📋 复制 YAML (Copy)")
        yaml_copy_btn.clicked.connect(lambda: self._copy_to_clipboard(self.yaml_preview.toPlainText()))
        yaml_layout.addWidget(yaml_copy_btn)
        splitter.addWidget(yaml_box)

        prop_box = QGroupBox("EB Tresos 资源属性文件 (*.properties)")
        prop_layout = QVBoxLayout(prop_box)
        self.prop_preview = QTextEdit()
        self.prop_preview.setFont(QFont("Menlo, Monaco, Consolas, Courier New", 10))
        self.prop_preview.setReadOnly(True)
        prop_layout.addWidget(self.prop_preview)

        prop_export_btn = QPushButton("📄 导出 .properties 文件... (Export)")
        prop_export_btn.clicked.connect(self._on_export_properties_clicked)
        prop_layout.addWidget(prop_export_btn)
        splitter.addWidget(prop_box)

        splitter.setSizes([450, 450])
        layout.addWidget(splitter, 1)

        ecu_box = QGroupBox("ECU 资源摘要与一致性检查（编辑请在“4. ECU 资源”页进行）")
        ecu_layout = QVBoxLayout(ecu_box)
        self.ecu_preview = QTextEdit()
        self.ecu_preview.setFont(QFont("Menlo, Monaco, Consolas, Courier New", 10))
        self.ecu_preview.setReadOnly(True)
        self.ecu_preview.setPlaceholderText("尚无 ECU 资源。可在“4. ECU 资源”页导入 .properties 文件。")
        self.ecu_preview.setMaximumHeight(110)
        ecu_layout.addWidget(self.ecu_preview)

        self.consistency_label = QLabel()
        self.consistency_label.setWordWrap(True)
        self.consistency_label.setStyleSheet("color: #8a4b00;")
        ecu_layout.addWidget(self.consistency_label)
        layout.addWidget(ecu_box)

        self._preview_tab = tab
        self.tabs.addTab(tab, "6. 预览与导出 (Preview & Export)")

    def _populate_clone_dropdown(self):
        """Populate the clone combo box with existing chips from database"""
        self.clone_combo.clear()
        self.clone_combo.addItem("-- 选择要克隆的芯片模版 --", None)
        for chip_name in sorted(self.chip_database.list_chips()):
            self.clone_combo.addItem(chip_name, chip_name)

    def _on_open_clicked(self):
        """Load selected chip from library for in-place editing."""
        chip_name = self.clone_combo.currentData()
        if not chip_name:
            QMessageBox.information(self, "提示", "请先从下拉菜单中选择一个要打开的芯片型号。")
            return
        if chip_name == self._editing_name and not self._has_unsaved_edits():
            self.status_label.setText(f"当前正在编辑: {chip_name}")
            return
        if not self._confirm_discard_edits(
            f"打开 {chip_name} 会替换正在编辑的内容，未保存的修改将丢失。是否继续？"
        ):
            return
        if self._load_chip_by_name(chip_name):
            self.status_label.setText(f"已载入芯片用于原地编辑: {chip_name}")

    def _on_delete_chip_clicked(self):
        """Delete selected chip YAML from the chip library after confirmation."""
        chip_name = self.clone_combo.currentData()
        if not chip_name:
            QMessageBox.information(self, "提示", "请先从下拉菜单中选择一个要删除的芯片型号。")
            return

        target_file = self._get_save_dir() / f"{chip_name}.yaml"
        reply = QMessageBox.question(
            self,
            "删除芯片确认",
            f"确定要从芯片库中删除芯片 {chip_name} 吗？\n"
            + (f"将删除文件：{target_file}" if target_file.exists() else "将从当前芯片库移除注册。"),
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No,
        )
        if reply != QMessageBox.Yes:
            return

        if target_file.exists():
            try:
                target_file.unlink()
            except OSError as exc:
                QMessageBox.critical(self, "删除失败", f"无法删除芯片文件:\n{exc}")
                return

        was_editing = self._editing_name == chip_name
        self._library_mutated = True
        if self._last_saved_chip == chip_name:
            self._last_saved_chip = None
        self.chip_database.unregister_chip(chip_name)
        self._populate_clone_dropdown()
        if was_editing:
            next_chip = next(
                (self.clone_combo.itemData(i) for i in range(self.clone_combo.count())
                 if self.clone_combo.itemData(i)),
                None,
            )
            if next_chip:
                self._load_chip_by_name(next_chip)
            else:
                self._init_default_fields()
        self.status_label.setText(f"已从芯片库删除: {chip_name}")

    def _on_clone_clicked(self):
        """Clone selected chip into the designer"""
        chip_name = self.clone_combo.currentData()
        if not chip_name:
            QMessageBox.information(self, "提示", "请先从下拉菜单中选择一个要克隆的芯片型号。")
            return
        if not self._confirm_discard_edits(f"克隆 {chip_name} 会替换正在编辑的内容，未保存的修改将丢失。是否继续？"):
            return

        if not self._load_chip_by_name(chip_name):
            return
        # A clone is a new chip: set the copy name BEFORE marking clean so closing without edits does not warn
        self._editing_name = None
        self.name_edit.setText(f"{chip_name}_COPY")
        self._mark_clean()
        self.status_label.setText(f"已克隆芯片模板: {chip_name}")
        QMessageBox.information(self, "克隆成功", f"已成功载入 {chip_name} 的全部规格与引脚定义，您可以直接在此基础上修改。")

    def _load_chip_by_name(self, chip_name: str) -> bool:
        """Load chip by name into editor; every field is reset, nothing leaks from the previous chip"""
        chip = self.chip_database.get_chip(chip_name)
        if not chip:
            QMessageBox.warning(self, "未找到芯片", f"芯片库中不存在芯片: {chip_name}")
            return False

        self._base_chip = copy.deepcopy(chip)
        self._editing_name = chip.name
        self._confirmed_marks = set()
        self._set_ecu_resources(copy.deepcopy(chip.ecu_resources))
        mem_mark = unconfirmed_marks(chip).get("memory_regions")
        self._set_memory_regions(chip.memory_regions, unconfirmed_note=mem_mark)
        self._resource_version = chip.resource_version
        self._set_selectors(chip.selectors)

        self.name_edit.setText(chip.name)
        self.family_edit.setText(chip.family)
        self.package_edit.setText(chip.package)
        self.derivative_uuid_edit.setText(chip.derivative_uuid)
        self.desc_edit.setPlainText(chip.description)

        cores = chip.metadata.get('cores') if isinstance(chip.metadata.get('cores'), dict) else {}
        self.core_count_spin.blockSignals(True)
        self.core_count_spin.setValue(int(cores.get('count', 2)))
        self.core_count_spin.blockSignals(False)
        available = cores.get('available') or [f"CORE{i}" for i in range(self.core_count_spin.value())]
        self.avail_cores_edit.setText(", ".join(available))
        self.master_core_edit.setText(cores.get('master', "CORE0"))
        for field, edit in self.basic_edits.items():
            value = chip.metadata.get(field)
            edit.setText("" if value is None else str(value))
        self._show_basic_marks(chip)
        self._show_copy_notice(chip.name)

        self.peripheral_editor.set_resources(copy.deepcopy(chip.effective_resources()))

        self.pin_model.set_pins(chip.get_all_pins())
        self._mark_clean()
        return True

    def _mark_clean(self):
        """Remember the editor content as saved; repair & history are offered only for a library chip."""
        self._loaded_checksum = chip_checksum(self._build_current_chip())
        is_library_chip = self._editing_name is not None
        self.repair_btn.setEnabled(is_library_chip)
        self.history_btn.setEnabled(is_library_chip)

    def _has_unsaved_edits(self) -> bool:
        return chip_checksum(self._build_current_chip()) != self._loaded_checksum

    def _confirm_discard_edits(self, question: str) -> bool:
        """True when there is nothing unsaved, or the user agrees to drop it."""
        if not self._has_unsaved_edits():
            return True
        reply = QMessageBox.question(self, "放弃未保存的修改", question,
                                     QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        return reply == QMessageBox.Yes

    # --- basic data and the project's copy ---------------------------------------

    def _show_basic_marks(self, chip: Optional[ChipDefinition]):
        marks = unconfirmed_marks(chip) if chip is not None else {}
        for field, label in self.basic_mark_labels.items():
            note = marks.get(f"metadata.{field}")
            label.setText(("⚠ 待填写" if note == TO_FILL_IN else f"⚠ 待确认：{note}") if note else "")
            label.setVisible(bool(note))

    def _basic_field_problems(self) -> List[Tuple[str, str]]:
        """(field, message) for each basic field whose text has the wrong form."""
        problems = []
        for field, label in BASIC_FIELDS:
            text = self.basic_edits[field].text().strip()
            if not text:
                continue
            if field == "cpu_frequency":
                if not (text.isdigit() and int(text) > 0):
                    problems.append((field, f"{label} 应为正整数（Hz），当前为 '{text}'"))
            elif not _SIZE.match(text):
                problems.append((field, f"{label} 应为带单位的容量（如 4MB、512KB），当前为 '{text}'"))
        return problems

    def _apply_basic_fields(self, chip: ChipDefinition, base: Optional[ChipDefinition]):
        """Write the basic fields into ``chip.metadata``; an emptied field is left out and marked 待填写.

        A field the base chip never had stays absent and unmarked, so loading an
        existing chip does not add marks to it.
        """
        base_meta = base.metadata if base is not None and base.metadata else {}
        marks = unconfirmed_marks(chip)
        for field, _label in BASIC_FIELDS:
            text = self.basic_edits[field].text().strip()
            if text:
                old = base_meta.get(field)
                if old is not None and str(old) == text:
                    chip.metadata[field] = copy.deepcopy(old)       # keep the stored type
                elif field == "cpu_frequency" and text.isdigit():
                    chip.metadata[field] = int(text)
                else:
                    chip.metadata[field] = text
            else:
                chip.metadata.pop(field, None)
                if base is None or field in base_meta:
                    marks.setdefault(f"metadata.{field}", TO_FILL_IN)
        if marks:
            chip.metadata["unconfirmed"] = marks
        else:
            chip.metadata.pop("unconfirmed", None)

    def _project_copy_differs(self, chip_name: Optional[str]) -> bool:
        store = getattr(self._project, "chip_store", None) if self._project is not None else None
        if not chip_name or store is None:
            return False
        try:
            local = store.load(chip_name)
        except Exception:  # noqa: BLE001 - a notice must never break loading
            return False
        library = self.chip_database.get_chip(chip_name)
        return local is not None and library is not None and chip_checksum(local) != chip_checksum(library)

    def _show_copy_notice(self, chip_name: Optional[str]):
        differs = self._project_copy_differs(chip_name)
        self.copy_notice_label.setText(
            f"⚠ 工程正在使用 chips/ 里自己的 {chip_name} 副本，与芯片库不同；这里编辑的是芯片库，"
            "保存后需在“项目属性”里点 “Update from Library” 才会进入工程。" if differs else "")
        self.copy_notice_label.setVisible(differs)

    def _tell_project_copy(self, chip_name: str):
        from ..wizards.chip_repair_wizard import project_copy_notice
        notice = project_copy_notice(self._project, self.chip_database, chip_name)
        if notice:
            QMessageBox.information(self, "工程副本未更新", notice)

    @staticmethod
    def _format_history_entries(entries: List[Dict[str, Any]]) -> str:
        """Render chip repair history entries (newest first) into readable text."""
        if not entries:
            return "暂无修改历史记录。"

        def _fmt_mark_item(item: Any) -> str:
            if isinstance(item, dict):
                field = item.get("field") or ""
                note = item.get("note") or ""
                return f"{field}（{note}）" if note else str(field)
            return str(item)

        blocks: List[str] = []
        for idx, entry in enumerate(reversed(entries), 1):
            ver = entry.get("resource_version") or {}
            ver_str = f"{ver.get('old') or '—'} → {ver.get('new') or '—'}" if isinstance(ver, dict) else str(ver)
            lines = [
                f"[{idx}] 版本: {ver_str}",
                f"    时间: {entry.get('timestamp') or entry.get('date') or '未知'}",
                f"    作者: {entry.get('author') or '未知'} | 来源: {entry.get('source') or '未知'}",
            ]
            if entry.get("note"):
                lines.append(f"    备注: {entry['note']}")

            # Real chip_repair._history_entry format: ecu_resources = {"added": [...], "changed": [...], "removed": [...]}
            ecu_diff = entry.get("ecu_resources")
            if isinstance(ecu_diff, dict):
                ecu_lines: List[str] = []
                for item in ecu_diff.get("added") or []:
                    if isinstance(item, dict):
                        ecu_lines.append(f"      + {item.get('key', '')} = {item.get('new')!r}")
                for item in ecu_diff.get("changed") or []:
                    if isinstance(item, dict):
                        ecu_lines.append(f"      ~ {item.get('key', '')}: {item.get('old')!r} → {item.get('new')!r}")
                for item in ecu_diff.get("removed") or []:
                    if isinstance(item, dict):
                        ecu_lines.append(f"      - {item.get('key', '')} (原值 {item.get('old')!r})")
                if ecu_lines:
                    lines.append(f"    ECU 资源变更 ({len(ecu_lines)}):")
                    lines.extend(ecu_lines[:15])
                    if len(ecu_lines) > 15:
                        lines.append(f"      ... 其余 {len(ecu_lines) - 15} 条")

            meta_diff = entry.get("metadata")
            if isinstance(meta_diff, list) and meta_diff:
                lines.append(f"    元数据变更 ({len(meta_diff)}):")
                for item in meta_diff[:10]:
                    if isinstance(item, dict):
                        lines.append(f"      ~ {item.get('field', '')}: {item.get('old')!r} → {item.get('new')!r}")
                    else:
                        lines.append(f"      - {item}")

            # Legacy/generic list fallback
            changes = entry.get("changes") or entry.get("ecu_changes")
            if isinstance(changes, list) and changes:
                lines.append(f"    变更条目 ({len(changes)}):")
                for ch in changes[:15]:
                    lines.append(f"      - {ch}")
                if len(changes) > 15:
                    lines.append(f"      ... 其余 {len(changes) - 15} 条")

            confirmed = entry.get("confirmed")
            if isinstance(confirmed, list) and confirmed:
                lines.append(f"    已确认 ({len(confirmed)}): " + ", ".join(_fmt_mark_item(c) for c in confirmed[:10]))

            marked = entry.get("marked")
            if isinstance(marked, list) and marked:
                lines.append(f"    新标记 ({len(marked)}): " + ", ".join(_fmt_mark_item(m) for m in marked[:10]))

            blocks.append("\n".join(lines))
        return "\n\n".join(blocks)

    def _on_history_clicked(self):
        """Show read-only repair history from ``history/<chip>.yaml``."""
        from ...core.hardware.chip_repair import read_history

        name = self._editing_name
        if not name:
            return
        chip_file = self._get_save_dir() / f"{name}.yaml"
        entries = read_history(chip_file)
        text = self._format_history_entries(entries)

        dlg = QDialog(self)
        dlg.setWindowTitle(f"修改历史 - {name}")
        dlg.resize(640, 440)
        layout = QVBoxLayout(dlg)
        viewer = QTextEdit()
        viewer.setReadOnly(True)
        viewer.setFont(QFont("Menlo, Monaco, Consolas, Courier New", 10))
        viewer.setPlainText(text)
        layout.addWidget(viewer, 1)
        close_btn = QPushButton("关闭")
        close_btn.clicked.connect(dlg.accept)
        layout.addWidget(close_btn, alignment=Qt.AlignRight)
        dlg.exec()

    def _on_sync_all_from_ecu_clicked(self):
        """Sync metadata.cores, resources (peripherals), and ports from ecu_resources in one step."""
        if not self._ecu_resources:
            QMessageBox.information(
                self,
                "无可用推导数据",
                "当前芯片尚未加载 ECU 资源。请先在“4. ECU 资源”页导入 .properties 文件或填写相关键值。",
            )
            return
        before = self._build_current_chip()
        probe = copy.deepcopy(before)
        summary = sync_derived_fields_from_ecu(probe)

        cores_changed = bool(summary["cores_updated"])
        periph_changed = any(
            before.resources.get(t) != probe.resources.get(t)
            for t in summary["peripheral_types"]
        )
        ports_changed = bool(summary["port_count"]) and before.ports != probe.ports

        if not (cores_changed or periph_changed or ports_changed):
            QMessageBox.information(
                self,
                "无需同步",
                "当前 ECU 资源没有可同步的核数、外设或引脚差异。",
            )
            return

        overwritten: List[str] = []
        if periph_changed:
            over_types = [
                t for t in summary["peripheral_types"]
                if before.resources.get(t) and before.resources.get(t) != probe.resources.get(t)
            ]
            if over_types:
                overwritten.append(f"外设实例（{', '.join(over_types)}）")
        if ports_changed and before.ports:
            overwritten.append(
                f"引脚表（{len(before.ports)} 端口 / {sum(len(p) for p in before.ports.values())} 引脚）"
            )
        if overwritten:
            reply = QMessageBox.question(
                self,
                "同步全部派生数据",
                "以下现有派生数据将被 ECU 资源的推导结果覆盖，手工修改会丢失：\n"
                + "\n".join(f"  • {item}" for item in overwritten)
                + "\n\n是否继续同步？",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No,
            )
            if reply != QMessageBox.Yes:
                self.status_label.setText("已取消从 ECU 同步全部派生数据")
                return

        updated_parts: List[str] = []
        if cores_changed:
            cores = probe.metadata.get("cores") or {}
            if "count" in cores:
                self.core_count_spin.blockSignals(True)
                self.core_count_spin.setValue(int(cores["count"]))
                self.core_count_spin.blockSignals(False)
            if "available" in cores:
                self.avail_cores_edit.setText(", ".join(cores["available"]))
            if "master" in cores:
                self.master_core_edit.setText(str(cores["master"]))
            self._refresh_typed_differences()
            updated_parts.append("CPU 核配置")

        if periph_changed:
            self.peripheral_editor.set_resources(copy.deepcopy(probe.resources))
            updated_parts.append(
                f"外设 {len(summary['peripheral_types'])} 类/{summary['peripheral_count']} 个实例"
            )

        if ports_changed:
            self.pin_model.set_pins(probe.get_all_pins())
            updated_parts.append(
                f"引脚 {summary['port_count']} 端口/{summary['pin_count']} 个引脚"
            )

        if self.tabs.currentWidget() is getattr(self, "_preview_tab", None):
            self._on_tab_changed(self.tabs.currentIndex())

        self.status_label.setText(f"已从 ECU 同步：{'，'.join(updated_parts)}")

    def _confirmable_marks(self) -> Dict[str, str]:
        """Return non-placeholder ``metadata.unconfirmed`` entries eligible for confirmation."""
        marks = unconfirmed_marks(self._build_current_chip())
        return {k: str(v) for k, v in marks.items() if v != TO_FILL_IN}

    def confirm_marks(self, keys: List[str]) -> int:
        """Mark the given confirmable keys as confirmed in editor state (persisted on save).

        Entries still marked ``待填写`` (``TO_FILL_IN``) remain unconfirmable until filled.
        """
        confirmable = self._confirmable_marks()

        count = 0
        for key in keys:
            if key not in confirmable:
                continue
            if key not in self._confirmed_marks:
                self._confirmed_marks.add(key)
                count += 1
            if key == "memory_regions":
                self._memory_confirmed = True
                self._memory_note = ""
                self.memory_editor.clear_import_note()
                self.memory_editor.set_unconfirmed_mark(None)

        if count:
            self._show_basic_marks(self._build_current_chip())
            if self.tabs.currentWidget() is getattr(self, "_preview_tab", None):
                self._on_tab_changed(self.tabs.currentIndex())
        return count

    def _on_batch_confirm_clicked(self):
        """Open a checklist dialog to confirm multiple ``metadata.unconfirmed`` entries."""
        confirmable = self._confirmable_marks()
        if not confirmable:
            QMessageBox.information(
                self,
                "无待确认项",
                "当前没有可直接确认的待确认标记（值为空的“待填写”项请先填值）。",
            )
            return

        dlg = QDialog(self)
        dlg.setWindowTitle("批量确认待确认项 (Unconfirmed)")
        dlg.resize(540, 360)
        layout = QVBoxLayout(dlg)

        hint = QLabel("勾选已核对无误的条目，点击“确认所选”后将在保存芯片时从 unconfirmed 中移除：")
        hint.setWordWrap(True)
        layout.addWidget(hint)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        inner = QWidget()
        inner_layout = QVBoxLayout(inner)
        checkboxes: Dict[str, QCheckBox] = {}
        for key in sorted(confirmable):
            cb = QCheckBox(f"{key} — {confirmable[key]}")
            cb.setChecked(True)
            inner_layout.addWidget(cb)
            checkboxes[key] = cb
        inner_layout.addStretch()
        scroll.setWidget(inner)
        layout.addWidget(scroll, 1)

        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        ok_btn = buttons.button(QDialogButtonBox.Ok)
        if ok_btn is not None:
            ok_btn.setText("确认所选")
        buttons.accepted.connect(dlg.accept)
        buttons.rejected.connect(dlg.reject)
        layout.addWidget(buttons)

        if dlg.exec() == QDialog.Accepted:
            chosen = [k for k, cb in checkboxes.items() if cb.isChecked()]
            confirmed_count = self.confirm_marks(chosen)
            if confirmed_count:
                self.status_label.setText(f"已确认 {confirmed_count} 项待确认标记（保存芯片后生效）")

    def _on_repair_clicked(self):
        """Repair the chip being edited in the repair wizard, then reload it."""
        from ..wizards.chip_repair_wizard import ChipRepairWizard

        name = self._editing_name
        if not name:
            return
        if self._has_unsaved_edits():
            reply = QMessageBox.question(
                self, "放弃未保存的修改",
                f"{name} 有未保存的修改。修复向导以芯片库中已保存的版本为准，"
                "修复完成后会重新载入芯片，未保存的修改将丢失。是否继续？",
                QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
            if reply != QMessageBox.Yes:
                return
        wizard = ChipRepairWizard(self.chip_database, name, self._project, parent=self)
        wizard.chip_repaired.connect(self._on_chip_repaired)
        wizard.exec()

    def _on_chip_repaired(self, chip_name: str):
        self._load_chip_by_name(chip_name)
        self._last_saved_chip = chip_name
        self.status_label.setText(f"✅ 已修复芯片: {chip_name}（版本 {self._resource_version}）")
        self.chip_saved.emit(chip_name)
        self._tell_project_copy(chip_name)

    def _init_default_fields(self):
        """Set up initial blank values"""
        self._base_chip = None
        self._editing_name = None
        self._confirmed_marks = set()
        self._set_ecu_resources({})
        self._set_memory_regions([])
        self._resource_version = ""
        self._set_selectors({})
        self.peripheral_editor.set_resources({})
        self.name_edit.setText("NEW_MCU_SERIES")
        self.family_edit.setText("THA6")
        self.package_edit.setText("LQFP144")
        self.derivative_uuid_edit.setText("")
        self.desc_edit.setText("Automotive MCU Resource Definition")
        for edit in self.basic_edits.values():
            edit.clear()
        self._show_basic_marks(None)
        self._show_copy_notice(None)
        self._mark_clean()

    def _core_list(self) -> List[str]:
        return [c.strip() for c in self.avail_cores_edit.text().split(",") if c.strip()]

    def _update_core_defaults(self, count: int):
        """Follow the core count with CORE0..CORE<n-1>, unless the list was typed by hand."""
        current = self._core_list()
        if current and current != [f"CORE{i}" for i in range(len(current))]:
            return      # a hand-written list (e.g. CORE0, CORE2) is the user's; the save checks it
        cores = [f"CORE{i}" for i in range(count)]
        self.avail_cores_edit.setText(", ".join(cores))
        if self.master_core_edit.text() not in cores:
            self.master_core_edit.setText("CORE0")

    def _core_field_problems(self, cores: Dict[str, Any]) -> List[str]:
        """Disagreements between the core count, the core list and the master core."""
        problems = []
        if cores['count'] != len(cores['available']):
            problems.append(f"CPU 核数为 {cores['count']}，可用核心列表却有 {len(cores['available'])} 个："
                            f"{', '.join(cores['available']) or '（空）'}")
        if len(set(cores['available'])) != len(cores['available']):
            problems.append("可用核心列表里有重复的核")
        if cores['master'] not in cores['available']:
            problems.append(f"主核 {cores['master']} 不在可用核心列表里")
        return problems

    def _on_import_pinout_clicked(self):
        """Launch file dialog to import pinout Excel/CSV"""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "选择引脚分配表 (Select Pinout Table)",
            str(Path.home()),
            "Pinout Tables (*.xlsx *.xlsm *.csv);;Excel Files (*.xlsx *.xlsm);;CSV Files (*.csv);;All Files (*)"
        )
        if not file_path:
            return
        self._import_pinout_file(Path(file_path))

    def _import_pinout_file(self, file_path: Path):
        result = self.importer.import_file(file_path)
        if not result.success:
            err_msg = "\n".join(result.errors[:5])
            QMessageBox.critical(self, "导入失败", f"无法解析引脚表:\n{err_msg}")
            return

        existing = len(self.pin_model.pins())
        if existing:
            reply = QMessageBox.question(
                self, "替换现有引脚",
                f"当前已有 {existing} 个引脚，导入将替换为表格中的 {result.total_pins} 个引脚。是否继续？",
                QMessageBox.Yes | QMessageBox.No, QMessageBox.No
            )
            if reply != QMessageBox.Yes:
                return

        self.pin_model.set_pins([p for pins in result.ports.values() for p in pins])

        warn_info = ""
        if result.warnings:
            shown = "\n".join(result.warnings[:10])
            more = f"\n... 另有 {len(result.warnings) - 10} 条" if len(result.warnings) > 10 else ""
            warn_info = f"\n\n警告 {len(result.warnings)} 条:\n{shown}{more}"
        QMessageBox.information(
            self,
            "导入成功",
            f"成功导入 {result.total_pins} 个引脚，分布在 {len(result.ports)} 个端口中！{warn_info}"
        )
        self.status_label.setText(f"成功导入引脚表: {file_path.name} ({result.total_pins} 个引脚)")

    def _on_pin_model_changed(self, *args):
        """Keep the port filter list and statistics in sync with the model"""
        ports = sorted({p.port for p in self.pin_model.pins()})
        current = self.port_filter_combo.currentText()
        self.port_filter_combo.blockSignals(True)
        self.port_filter_combo.clear()
        self.port_filter_combo.addItem(ALL_PORTS_LABEL)
        self.port_filter_combo.addItems(ports)
        idx = self.port_filter_combo.findText(current)
        self.port_filter_combo.setCurrentIndex(idx if idx != -1 else 0)
        self.port_filter_combo.blockSignals(False)
        self._filter_pin_table(self.port_filter_combo.currentText())

        total = len(self.pin_model.pins())
        dups = self.pin_model.duplicates()
        dup_info = f"，⚠ {len(dups)} 处重复" if dups else ""
        self.pin_stats_label.setText(f"共 {len(ports)} 个端口，{total} 个引脚{dup_info}")
        self._refresh_pin_warning()

    def _refresh_pin_warning(self):
        if not hasattr(self, "pin_warning_label"):
            return
        probe = ChipDefinition(name="", ports=self.pin_model.ports_dict(), ecu_resources=self._ecu_resources)
        messages = pin_table_differences(probe)
        self.pin_warning_label.setText("⚠ " + "\n⚠ ".join(messages) if messages else "")
        self.pin_warning_label.setVisible(bool(messages))

    def _on_derive_pins_clicked(self):
        """Replace the pin table with the one derived from the ECU resources (asks first)."""
        derived = ports_from_ecu(self._ecu_resources)
        if not derived:
            QMessageBox.information(
                self, "无可用推导数据",
                "ECU 资源中没有 Port 数据（Port.AvailablePortsID 与 Port.Port<N>_AvailablePins）。\n"
                "请先在“4. ECU 资源”页导入 Port 的 .properties 文件。")
            return
        current = self.pin_model.ports_dict()
        new_pins = sum(len(p) for p in derived.values())
        if current == derived:
            self.status_label.setText("引脚表已与 ECU 资源一致，未改动")
            return
        if current:
            old_pins = sum(len(p) for p in current.values())
            reply = QMessageBox.question(
                self, "替换引脚表",
                f"当前引脚表有 {len(current)} 个端口、{old_pins} 个引脚，将整体替换为 ECU 资源推导出的 "
                f"{len(derived)} 个端口、{new_pins} 个引脚，手工修改的引脚和复用功能会丢失。是否继续？",
                QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
            if reply != QMessageBox.Yes:
                self.status_label.setText("已取消从 ECU 资源生成引脚表，引脚表未改动")
                return
        self.pin_model.set_pins([p for pins in derived.values() for p in pins])
        self.status_label.setText(f"已从 ECU 资源生成引脚表：{len(derived)} 个端口，{new_pins} 个引脚")

    def _filter_pin_table(self, filter_port: str):
        """Show only pins of the selected port (exact match, PORT_1 != PORT_10)"""
        if not filter_port or filter_port == ALL_PORTS_LABEL:
            self.pin_proxy.setFilterRegularExpression(QRegularExpression())
        else:
            self.pin_proxy.setFilterRegularExpression(
                QRegularExpression(f"^{QRegularExpression.escape(filter_port)}$")
            )

    def _on_add_pin_clicked(self):
        """Add a new pin row"""
        port = self.port_filter_combo.currentText()
        if not port or port == ALL_PORTS_LABEL:
            existing_ports = sorted({p.port for p in self.pin_model.pins()})
            port = existing_ports[0] if existing_ports else "PORT_A"

        existing_pins = [p.pin for p in self.pin_model.pins() if p.port == port]
        next_pin = max(existing_pins) + 1 if existing_pins else 0

        row = self.pin_model.add_pin(PortPinDef(
            name=f"P{port.replace('PORT_', '')}{next_pin}",
            port=port,
            pin=next_pin,
            alternate_functions=["GPIO"],
            default_direction="INPUT"
        ))
        proxy_index = self.pin_proxy.mapFromSource(self.pin_model.index(row, PinTableModel.COL_NAME))
        if proxy_index.isValid():
            self.pin_table.setCurrentIndex(proxy_index)
            self.pin_table.scrollTo(proxy_index)

    def _on_delete_pin_clicked(self):
        """Delete selected rows"""
        rows = [
            self.pin_proxy.mapToSource(idx).row()
            for idx in self.pin_table.selectionModel().selectedRows()
        ]
        if rows:
            self.pin_model.remove_rows(rows)

    def _build_current_chip(self) -> ChipDefinition:
        """Construct a ChipDefinition (independent copy) from all tabs"""
        base = self._base_chip
        initial_metadata = copy.deepcopy(base.metadata) if base and base.metadata else {}

        chip = ChipDefinition(
            name=self.name_edit.text().strip() or "UNNAMED_CHIP",
            family=self.family_edit.text().strip(),
            package=self.package_edit.text().strip(),
            description=self.desc_edit.toPlainText().strip(),
            ports=copy.deepcopy(self.pin_model.ports_dict()),
            resources=self.peripheral_editor.resources(),
            metadata=initial_metadata,
            ecu_resources=copy.deepcopy(self._ecu_resources),
            resource_version=self._resource_version,
            derivative_uuid=self.derivative_uuid_edit.text().strip(),
            vector_derivative_id=base.vector_derivative_id if base else "",
            aliases=list(base.aliases) if base else [],
            # the page "5. 物理存储" owns the address map; a chip never loaded into the page has none
            memory_regions=copy.deepcopy(self._memory_regions),
        )
        try:
            chip.selectors = self._selectors_from_table()
        except ValueError:
            chip.selectors = {}

        chip.metadata['cores'] = {
            'count': self.core_count_spin.value(),
            'available': self._core_list(),
            'master': self.master_core_edit.text().strip() or "CORE0",
        }
        self._apply_basic_fields(chip, base)
        self._apply_memory_mark(chip)
        if getattr(self, "_confirmed_marks", None):
            marks = unconfirmed_marks(chip)
            for key in list(self._confirmed_marks):
                if marks.get(key) != TO_FILL_IN:
                    marks.pop(key, None)
            if marks:
                chip.metadata["unconfirmed"] = marks
            else:
                chip.metadata.pop("unconfirmed", None)

        # Entries the needed-keys guide added stay marked 待填写 until they get a value
        return drop_filled_marks(mark_to_fill_in(chip, self.ecu_editor.added_placeholders()))

    def _apply_memory_mark(self, chip: ChipDefinition):
        """Apply or clear the ``unconfirmed['memory_regions']`` mark on ``chip``."""
        marks = unconfirmed_marks(chip)
        if self._memory_note:
            marks["memory_regions"] = self._memory_note
            chip.metadata["unconfirmed"] = marks
        elif self._memory_confirmed and "memory_regions" in marks:
            marks.pop("memory_regions", None)
            if marks:
                chip.metadata["unconfirmed"] = marks
            else:
                chip.metadata.pop("unconfirmed", None)

    def _on_tab_changed(self, index: int):
        """Update preview when the Preview tab is selected."""
        current = self.tabs.widget(index)
        if current is getattr(self, "_preview_tab", None):
            chip = self._build_current_chip()
            self.yaml_preview.setPlainText(self.exporter.to_yaml_string(chip))
            cores = chip.metadata['cores']
            text = self.exporter.to_properties_string(
                chip, num_cores=cores['count'], available_cores=cores['available'], master_core=cores['master']
            )
            if not chip.ecu_resources:
                text = FALLBACK_NOTE + text
            self.prop_preview.setPlainText(text)
            self.ecu_preview.setPlainText(describe_ecu_resources(chip.ecu_resources))
            self.consistency_label.setText("\n".join(
                check_consistency(flatten_ecu_resources(chip.ecu_resources))
                + typed_field_differences(chip) + pin_table_differences(chip)))
        elif current is getattr(self, "_basic_tab", None):
            self._refresh_typed_differences()

    def _copy_to_clipboard(self, text: str):
        """Copy string to system clipboard"""
        QGuiApplication.clipboard().setText(text)
        self.status_label.setText("已复制到剪贴板！")

    def _on_import_properties_clicked(self):
        """Merge the keys of one or more .properties files into the chip's ECU resources"""
        file_paths, _ = QFileDialog.getOpenFileNames(
            self, "导入 EB Tresos 属性文件", str(Path.home()),
            "Properties Files (*.properties);;All Files (*)"
        )
        if not file_paths:
            return

        scratch = ChipDefinition(name=self.name_edit.text().strip() or "UNNAMED_CHIP",
                                 ecu_resources=copy.deepcopy(self._ecu_resources))
        try:
            count = self.chip_database.import_ecu_resources_from_properties(
                scratch, [Path(p) for p in file_paths])
        except Exception as e:
            logger.exception("Failed to import properties")
            QMessageBox.critical(self, "导入错误", f"无法解析属性文件:\n{str(e)}")
            return

        self._set_ecu_resources(scratch.ecu_resources)
        self.status_label.setText(f"已导入 {count} 个键（来自 {len(file_paths)} 个文件），保存芯片后写入 YAML")

    def _on_export_properties_clicked(self):
        """Export .properties file via file dialog"""
        chip = self._build_current_chip()
        if chip.ecu_resources:
            # One file per module, content only from the chip's ecu_resources
            target_dir = QFileDialog.getExistingDirectory(
                self, "选择导出目录（每个模块一个 .properties 文件）", str(Path.home()))
            if not target_dir:
                return
            try:
                written = self.exporter.save_module_properties(chip, Path(target_dir))
            except Exception as e:
                QMessageBox.critical(self, "导出错误", f"导出失败:\n{str(e)}")
                return
            QMessageBox.information(
                self, "导出成功",
                "成功导出属性文件:\n" + "\n".join(str(p) for p in written))
            self.status_label.setText(f"已导出 {len(written)} 个属性文件")
            return
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "导出 EB Tresos 属性文件",
            f"CotexR52_{chip.name}.properties",
            "Properties Files (*.properties);;All Files (*)"
        )
        if not file_path:
            return

        cores = chip.metadata['cores']
        try:
            self.exporter.save_properties(
                chip, Path(file_path),
                num_cores=cores['count'], available_cores=cores['available'], master_core=cores['master']
            )
            QMessageBox.information(self, "导出成功", f"成功导出属性文件:\n{file_path}")
            self.status_label.setText(f"已导出属性文件: {Path(file_path).name}")
        except Exception as e:
            QMessageBox.critical(self, "导出错误", f"导出失败:\n{str(e)}")

    def _on_save_clicked(self):
        """Save the chip definition to <data dir>/<name>.yaml and register it"""
        chip = self._build_current_chip()
        if not CHIP_NAME_PATTERN.match(chip.name) or chip.name == "UNNAMED_CHIP":
            QMessageBox.warning(
                self, "验证失败",
                "请输入有效的芯片型号名称！\n仅允许字母、数字、下划线、点和连字符，且不能以符号开头。"
            )
            self.tabs.setCurrentWidget(self._basic_tab)
            self.name_edit.setFocus()
            return

        dups = self.pin_model.duplicates()
        if dups:
            listed = ", ".join(f"{port}/{pin}" for port, pin in sorted(dups)[:10])
            QMessageBox.warning(self, "引脚重复", f"以下引脚重复定义（已标红），请修正后再保存:\n{listed}")
            self.tabs.setCurrentWidget(self._pinout_tab)
            return

        if not chip.ports:
            reply = QMessageBox.question(
                self,
                "引脚表为空",
                "当前芯片尚未定义任何端口与引脚，确定要保存吗？",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No
            )
            if reply != QMessageBox.Yes:
                self.tabs.setCurrentWidget(self._pinout_tab)
                return

        try:
            self._selectors_from_table()
        except ValueError as e:
            QMessageBox.warning(self, "选择器无效", str(e))
            self.tabs.setCurrentWidget(self._basic_tab)
            return

        try:
            self.peripheral_editor.validated_resources()
        except ValueError as e:
            QMessageBox.warning(self, "外设实例无效", str(e))
            self.tabs.setCurrentWidget(self._peripherals_tab)
            return

        memory_errors = self.memory_editor.blocking_problems()
        if memory_errors:
            QMessageBox.warning(self, "物理存储无效", "\n".join(memory_errors))
            self.tabs.setCurrentWidget(self._memory_tab)
            return

        basic_problems = self._basic_field_problems()
        if basic_problems:
            QMessageBox.warning(self, "基础信息格式不对", "\n".join(m for _f, m in basic_problems))
            self.tabs.setCurrentWidget(self._basic_tab)
            self.basic_edits[basic_problems[0][0]].setFocus()
            return

        core_problems = self._core_field_problems(chip.metadata['cores'])
        if core_problems:
            reply = QMessageBox.question(
                self, "核心信息不一致",
                "\n".join(core_problems) + "\n\n确定要保存吗？",
                QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
            if reply != QMessageBox.Yes:
                self.tabs.setCurrentWidget(self._basic_tab)
                self.avail_cores_edit.setFocus()
                return

        pending = count_placeholders(chip.ecu_resources)
        if pending:
            reply = QMessageBox.question(
                self,
                "ECU 资源待填写",
                f"仍有 {pending} 个 ECU 资源条目的值为空（待填写）。\n"
                "空值会让 ecu:get() 得到空结果，确定要保存吗？",
                QMessageBox.Yes | QMessageBox.No,
                QMessageBox.No
            )
            if reply != QMessageBox.Yes:
                self.ecu_editor.filter_combo.setCurrentIndex(1)     # show only the entries to fill in
                self.tabs.setCurrentWidget(self._ecu_tab)
                return

        target_file = self._get_save_dir() / f"{chip.name}.yaml"
        is_own_file = chip.name == self._editing_name
        if not is_own_file and (target_file.exists() or self.chip_database.get_chip(chip.name)):
            reply = QMessageBox.question(
                self, "覆盖确认",
                f"芯片 {chip.name} 已存在于芯片库中，是否覆盖？\n{target_file}",
                QMessageBox.Yes | QMessageBox.No, QMessageBox.No
            )
            if reply != QMessageBox.Yes:
                return

        if is_own_file and self._base_chip is not None and target_file.exists() and not self._has_unsaved_edits():
            self.status_label.setText(f"没有改动，未写入: {chip.name}")
            return

        # Editing a library chip is a repair: backup, new version and history entry
        result = None
        if is_own_file and self._base_chip is not None and target_file.exists():
            try:
                result = save_repaired_chip(self.chip_database, chip, self._base_chip,
                                            RepairRecord(source="设计器手工编辑"), path=target_file)
            except ChipFileChanged as e:
                reply = QMessageBox.question(
                    self, "文件已被改动",
                    f"{e}\n\n仍然覆盖吗？覆盖不会留下修复历史，也不会备份。",
                    QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
                if reply != QMessageBox.Yes:
                    return
            except Exception as e:
                logger.exception("Failed to save chip definition")
                QMessageBox.critical(self, "保存错误", f"保存芯片定义失败:\n{str(e)}")
                return

        if result is None:
            try:
                self.exporter.save_yaml(chip, target_file)
            except Exception as e:
                logger.exception("Failed to save chip definition")
                QMessageBox.critical(self, "保存错误", f"保存芯片定义失败:\n{str(e)}")
                return
            self.chip_database.register_chip(copy.deepcopy(chip))
        elif result.saved:
            chip = copy.deepcopy(self.chip_database.get_chip(chip.name))
            self._resource_version = chip.resource_version
        self._base_chip = copy.deepcopy(chip)
        self._editing_name = chip.name
        self._last_saved_chip = chip.name
        self._library_mutated = True
        self._confirmed_marks = set()
        self._memory_note = ""
        self._memory_confirmed = False
        self.memory_editor.clear_import_note()
        self.memory_editor.set_unconfirmed_mark(unconfirmed_marks(chip).get("memory_regions"))
        self._mark_clean()
        self._populate_clone_dropdown()
        self._show_basic_marks(chip)
        self._show_copy_notice(chip.name)

        versioned = result is not None and result.saved
        self.status_label.setText(
            f"✅ 已成功保存芯片: {chip.name}" + (f"（版本 {chip.resource_version}）" if versioned else ""))
        self.status_label.setStyleSheet("color: #4caf50; font-weight: bold; font-size: 12px;")
        self.chip_saved.emit(chip.name)

        QMessageBox.information(
            self,
            "保存成功",
            f"芯片定义已成功保存到系统数据库！\n\n文件路径: {target_file}\n"
            + (f"版本 {chip.resource_version}，旧文件备份为 {result.backup.name}，修改记录已写入 history。\n"
               if versioned else "")
            + f"在后续的硬件映射向导和配置面板中，可以直接选择此芯片。\n\n"
            f"您可以继续编辑或导出 .properties 文件，也可以直接关闭。"
        )
        self._tell_project_copy(chip.name)

    def reject(self):
        """Closing after a successful save or deletion reports Accepted so callers using exec() refresh"""
        if not self._confirm_discard_edits("芯片定义有未保存的修改，关闭后将丢失。确定要关闭吗？"):
            return
        if self._last_saved_chip or getattr(self, "_library_mutated", False):
            self.accept()
        else:
            super().reject()
