"""Memory map workbench, tab "配置": the memory layout configuration (add-memory-layout-config).

Left: the scanned output sections with their status and target.  Right: the chip's physical
memories, their windows and the execution regions on them.  Sections are placed by dragging
them onto an execution region or with "+" / "−"; all three go through ``apply_placement``,
which calls ``LayoutSession.place`` / ``unplace``.  The rules are edited in ``RuleEditorDialog``.

update-linker-generator-authority adds, under the tree, the properties of the selected execution
region (kind, start mode with offset or fixed address, size, load region, limit alignment); the
load regions in ``LoadRegionDialog``; and "从链接文件导入…", which previews importing an ADS
scatter file (``ImportPreviewDialog``) and adds it only when confirmed.  An imported file is a
starting point: the configuration stays the source of the linker file.

Everything works on the ``LayoutSession`` of the window: changes are kept in memory, the
statuses follow at once, and "保存配置" writes ``memorymap.json``.  The diagnostics and layout
tabs describe the linker file on disk and do not follow the configuration until a linker file
is generated; the tab says so.
"""
import logging
from copy import copy
from dataclasses import replace
from pathlib import Path
from typing import Dict, List, Optional

from PySide6.QtCore import QItemSelection, QItemSelectionModel, QMimeData, QSignalBlocker, Qt, QUrl, Signal
from PySide6.QtGui import QColor, QDesktopServices
from .memory_map_help_dialog import MemoryMapHelpDialog
from PySide6.QtWidgets import (
    QAbstractItemView,
    QApplication,
    QCheckBox,
    QComboBox,
    QDialog,
    QDialogButtonBox,
    QFileDialog,
    QFormLayout,
    QFrame,
    QGridLayout,
    QGroupBox,
    QHBoxLayout,
    QHeaderView,
    QInputDialog,
    QLabel,
    QLineEdit,
    QListWidget,
    QMessageBox,
    QPlainTextEdit,
    QPushButton,
    QScrollArea,
    QSpinBox,
    QSplitter,
    QTableWidget,
    QTableWidgetItem,
    QTreeWidget,
    QTreeWidgetItem,
    QVBoxLayout,
    QWidget,
)

from ...core.hardware.memory_regions import group_memories
from ...core.memmap import rules as rl
from ...core.memmap import symbols as memmap_symbols
from ...core.memmap.check import CheckResult, SectionRow
from ...core.memmap.config import (
    DEFAULT_LIMIT_ALIGN,
    FIXED,
    KIND_LABELS,
    KIND_UNCONFIRMED_KEY,
    KINDS,
    OFFSET,
    STACK,
    START_LABELS,
    START_MODES,
    USER,
    ConfigError,
    ExecRegion,
    LoadRegion,
    MemoryMapConfig,
    Rule,
    MODE_STACK_COUNT_KEY,
    STARTUP_CORE_KEY,
    mode_stack_count,
    startup_core,
    region_doubts,
)
from ...core.memmap import linkfile as lf
from ...core.memmap.factory import load_factory
from ...core.memmap.generators import ADS, NOT_YET, compilers
from ...core.memmap.import_scatter import ImportPreview, apply_import, preview_import
from ...core.memmap.plan import LOAD_REGION_NAME, reserve_missing_cores, set_reserve_missing_cores
from ...core.memmap.regions import NO_LONGER_NEEDED
from ...core.memmap.session import project_dir
from ...core.memmap.symbols import startup_needs
from .memory_map_startup_dialog import StartupSettingsDialog
from .memory_region_editor import parse_hex

logger = logging.getLogger(__name__)

ALL = "全部"
SECTION_KINDS = ("TEXT", "RODATA", "DATA", "BSS")
MIME = "application/x-memmap-sections"
DISK_NOTE = ("诊断、布局页签描述的是磁盘上的链接文件，生成链接文件之前不会随这里的配置变化；"
             "这里的状态说明配置生效后段会放到哪里。")
NO_RESULT_NOTE = "还没有扫描结果：先在上方开始扫描，段才会列在左边。"
ORPHAN_GROUP = "未落在芯片窗口上的区域"
NO_CORE = "no-core"
STATUS_COLORS = {rl.MANUAL: QColor("#1f5fbf"), rl.NOT_PLACED: QColor("#a65e00"),
                 rl.AGAIN: QColor("#b00020")}
STATUS_TIPS = {
    rl.BY_RULE: "由规则列表自上而下匹配决定（手动放置优先于规则）",
    rl.MANUAL: "手动指定目标区域，优先于规则；点「←」可恢复由规则决定",
    rl.NOT_PLACED: "未命中任何兼容规则；请在右侧选区域点「→」，或点「规则…」补充规则",
    rl.AGAIN: "目标区域已缺失、窗口不在当前芯片上，或种类不再匹配，请重新放置或修正区域",
}
MARK_TIPS = {
    "必需": "代码直接引用了该区域的链接符号，不能删除或改名",
    "自定义": "用户手动新增的执行区域，可自由编辑或删除",
    "不再需要": ("这个区域原本是「必需」区域（来自芯片默认布局，或之前扫描到的代码），"
               "但最近一次扫描的源码里已经没有代码引用它的链接符号（Image$$区域名$$Base / Limit 等），"
               "当前也没有输出段放进来——生成的链接文件里它只是一个空区域，白占地址。"
               "工具不会自动删除；确认没有汇编/库用到后，可点「删除执行区域」，保留也不会出错。"),
    "待重新放置": "所在窗口与当前芯片不匹配，请在「窗口」下拉框重新选择",
}
ERROR_COLOR = "#b00020"
REGION, WINDOW = "region", "window"
UNCONFIRMED_MARK = "种类待确认"
NO_LOADS_NOTE = ("没有配置加载区域：生成时只有一个 ROM_CODE，放在第一个 flash 窗口上。"
                 "新增第一个加载区域之后，以这里的列表为准，第一个加载区域接收没有指定加载区域的执行区域。")
NO_CHIP_WINDOWS = "还不知道芯片的存储窗口（先在上方开始扫描）"


AFTER_TIP = ("起址由链接器决定：紧接前一个执行区域的实际结束地址，按本区域对齐（{align:#x}）向上取整；"
             "实际地址要生成链接文件并链接后，在 .map 或「布局」页签里查看。")


def start_text(region: ExecRegion, previous: Optional[str] = None, window_base: Optional[int] = None,
               first: bool = False) -> str:
    """How a region starts, short, for the tree.

    ``previous`` is the region it follows in its window (same chain as ``plan.build_plan``:
    by order, then name); ``first`` means it is the first region of its window and so starts
    at the window's base ``window_base``.  Without that context, the generic text is kept.
    """
    if region.start_mode == OFFSET:
        if window_base is not None:
            return f"窗口+{region.offset:#x}（{window_base + region.offset:#010x}）"
        return f"窗口+{region.offset:#x}"
    if region.start_mode == FIXED and region.address is not None:
        return f"{region.address:#010x}"
    if first:
        return f"窗口起始（{window_base:#010x}）" if window_base is not None else "窗口起始"
    if previous:
        return f"接 {previous} 之后"
    return "接上一个"


def import_preview_lines(preview: ImportPreview) -> List[str]:
    """What an import would do, as the lines of the preview."""
    lines = [f"文件：{preview.path}", ""]

    def part(title: str, items: List[str]):
        lines.append(f"{title}（{len(items)}）")
        lines.extend(f"  {item}" for item in items)
        lines.append("")

    part("新增加载区域", [f"{l.name}：窗口 {l.window}，大小 {l.size:#x}" for l in preview.load_regions])
    if preview.skipped_load_regions:
        part("配置里已有、不覆盖的加载区域", preview.skipped_load_regions)
    part("新增执行区域", [
        f"{r.name}：窗口 {r.window}，{KIND_LABELS.get(r.kind, r.kind)}，{START_LABELS[r.start_mode]}"
        + (f" {r.offset:#x}" if r.start_mode == OFFSET else "")
        + (f" {r.address:#x}" if r.start_mode == FIXED and r.address is not None else "")
        + (f"，大小 {r.size:#x}" if r.size is not None else "")
        + (f"，加载区域 {r.load_region}" if r.load_region else "")
        + (f"（{UNCONFIRMED_MARK}）" if r.name in preview.unconfirmed else "")
        for r in preview.regions])
    if preview.skipped_regions:
        part("配置里已有、不覆盖的执行区域", preview.skipped_regions)
    part("新增手动放置", [f"{section} → {region}" for section, region in preview.placements])
    if preview.skipped_placements:
        part("不覆盖的放置", [f"{s.section}：文件放在 {s.region}，已放在 {s.existing}"
                          for s in preview.skipped_placements])
    if preview.not_imported:
        part("不能导入", [n.text() for n in preview.not_imported])
    if preview.notes:
        part("近似导入，请核对", preview.notes)
    lines.append("导入不改规则；导入的区域和放置之后都可以在这里继续修改，生成时以配置为准。")
    return lines


def generation_preview_lines(generation, shown) -> List[str]:
    """What generating would write: the file, what it replaces, the warnings."""
    plan = generation.plan
    if shown.unchanged:
        what = "文件已存在且内容相同，写入不改变它"
    elif shown.replaces:
        what = f"替换现有文件，原文件备份为 {shown.backup.name}"
    else:
        what = "新建文件"
    lines = [f"写入：{shown.path}", f"{what}；{shown.size} 字节", "",
             f"加载区域 {len(plan.load_regions)} 个，执行区域 {len(plan.regions)} 个，"
             f"保留区域 {len(plan.reserved)} 个，界限区域 {len(plan.limit_regions())} 个", ""]
    for companion in generation.companion_files:
        preview = lf.preview(shown.path.parent / companion.file_name, companion.text)
        action = "内容未变" if preview.unchanged else (
            f"替换并备份为 {preview.backup.name}" if preview.replaces else "新建")
        lines.append(f"{companion.file_name}（{action}，{preview.size} 字节）")
    if generation.warnings:
        lines.append(f"警告（{len(generation.warnings)}，不阻止生成）")
        lines.extend(f"  {w}" for w in generation.warnings)
        lines.append("")
    lines.append("生成的文件只按这里的配置写出；不需要、也不参照厂商脚本。")
    return lines


def self_check_lines(path, shown, check, warnings):
    """(heading, lines) shown after writing: the self-check, with its honest limits."""
    status = "自检通过" if check.clean else "自检发现问题"
    heading = f"已生成 {path}（{'内容未变' if shown.unchanged else '已写入'}）；{status}"
    lines = [f"缺少链接符号 {len(check.missing_symbols)} 处，没有区域接收的段 {len(check.unplaced)} 个"]
    lines += [f"  {f.text}" for f in check.missing_symbols + check.unplaced]
    if warnings:
        lines.append(f"生成前的警告 {len(warnings)} 条（见预览）")
    lines.append(check.note)
    lines.append("诊断、布局页签要对照这个文件，请把它设为上方的链接文件后重新扫描")
    return heading, lines


def window_attributes(window) -> str:
    return "，".join((window.type, window.core_text(), "可缓存" if window.cacheable else "不可缓存"))


def match_text(match: dict) -> str:
    """A rule's conditions in Chinese."""
    parts = []
    if "name" in match:
        parts.append(f"名称 {match['name']}")
    if "kind" in match:
        kinds = match["kind"] if isinstance(match["kind"], (list, tuple)) else [match["kind"]]
        parts.append("种类 " + "/".join(kinds))
    if "core" in match:
        parts.append("无核" if match["core"] is None else f"核心 {match['core']}")
    if "cacheable" in match:
        parts.append("可缓存" if match["cacheable"] else "不可缓存")
    if "module" in match:
        parts.append(f"模块 {match['module']}")
    unknown = sorted(set(match) - {"name", "kind", "core", "cacheable", "module"})
    parts += [f"未知条件 {key}" for key in unknown]
    return "，".join(parts) or "（任意段）"


def _again(config) -> List[str]:
    return list(config.options.get(rl.AGAIN_KEY, []))


# --- drag and drop ---------------------------------------------------------------------

class SectionTable(QTableWidget):
    """The section table; dragging carries the output names of the selected rows."""

    def __init__(self, parent=None):
        super().__init__(0, 6, parent)
        self.setHorizontalHeaderLabels(["输出段", "种类", "核心", "模块", "状态", "目标"])
        self.verticalHeader().setVisible(False)
        self.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.setSelectionMode(QAbstractItemView.ExtendedSelection)
        self.setDragEnabled(True)
        self.setDragDropMode(QAbstractItemView.DragOnly)
        header = self.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Interactive)
        for column, width in enumerate((200, 48, 42, 85, 72, 130)):
            self.setColumnWidth(column, width)

    def mimeTypes(self):
        return [MIME]

    def mimeData(self, items):
        names = []
        for item in items:
            row = self.item(item.row(), 0)
            name = row.data(Qt.UserRole).output if row is not None else None
            if name and name not in names:
                names.append(name)
        return section_mime(names)


def section_mime(names: List[str]) -> QMimeData:
    mime = QMimeData()
    mime.setData(MIME, "\n".join(names).encode("utf-8"))
    return mime


class RegionTree(QTreeWidget):
    """Memory → window → execution region; sections are dropped on an execution region."""

    def __init__(self, tab: "ConfigTab"):
        super().__init__()
        self.tab = tab
        self.setHeaderLabels(["存储 / 窗口 / 执行区域", "种类", "标记", "段数", "起点", "大小", "加载区域"])
        for column, width in enumerate((300, 90, 160, 50, 110, 80, 100)):
            self.setColumnWidth(column, width)
        self.setAcceptDrops(True)
        self.viewport().setAcceptDrops(True)
        self.setDragDropMode(QAbstractItemView.DropOnly)
        self.setDropIndicatorShown(True)

    @staticmethod
    def region_of(item) -> Optional[str]:
        data = item.data(0, Qt.UserRole) if item is not None else None
        return data[1] if data and data[0] == REGION else None

    def _target(self, event) -> Optional[str]:
        if not event.mimeData().hasFormat(MIME):
            return None
        return self.region_of(self.itemAt(event.position().toPoint()))

    def dragEnterEvent(self, event):
        if event.mimeData().hasFormat(MIME):
            event.acceptProposedAction()
        else:
            event.ignore()

    def dragMoveEvent(self, event):
        if self._target(event):
            event.acceptProposedAction()
        else:
            event.ignore()

    def dropEvent(self, event):
        if self.tab.handle_drop(event.mimeData(), self.itemAt(event.position().toPoint())):
            event.acceptProposedAction()
        else:
            event.ignore()


# --- the tab ------------------------------------------------------------------------------

class ConfigTab(QWidget):
    """The configuration page of the memory map window."""

    config_changed = Signal()
    linker_generated = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.session = None
        self.result: Optional[CheckResult] = None
        self.rule_editor: Optional["RuleEditorDialog"] = None
        self.load_dialog: Optional["LoadRegionDialog"] = None
        self.help_dialog: Optional[MemoryMapHelpDialog] = None
        self.generated_path: Optional[Path] = None          # the linker file written last
        self.last_self_check: Optional[lf.SelfCheck] = None
        self._placements: Dict[str, rl.Placement] = {}
        self._build()

    # --- layout ----------------------------------------------------------------------

    def _build(self):
        root_layout = QVBoxLayout(self)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)
        # Scroll area ensures controls never crush into slivers in short embedded windows
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        body = QWidget()
        outer = QVBoxLayout(body)
        outer.setContentsMargins(4, 4, 4, 4)
        outer.setSpacing(4)
        scroll.setWidget(body)
        root_layout.addWidget(scroll)

        self.notes_panel = QWidget()
        notes_layout = QVBoxLayout(self.notes_panel)
        notes_layout.setContentsMargins(8, 6, 8, 6)
        self.notes_label = QLabel("")
        self.notes_label.setWordWrap(True)
        notes_layout.addWidget(self.notes_label)
        self.notes_panel.setVisible(False)

        row = QHBoxLayout()
        self.module_combo, self.core_combo = QComboBox(), QComboBox()
        self.kind_combo, self.status_combo = QComboBox(), QComboBox()
        self.kind_combo.addItem(ALL, None)
        for kind in SECTION_KINDS:
            self.kind_combo.addItem(kind, kind)
        self.status_combo.addItem(ALL, None)
        for status in (rl.BY_RULE, rl.MANUAL, rl.NOT_PLACED, rl.AGAIN):
            self.status_combo.addItem(rl.STATUS_LABELS[status], status)
        self._reset_filters()
        for label, combo in (("模块：", self.module_combo), ("核心：", self.core_combo),
                             ("种类：", self.kind_combo), ("状态：", self.status_combo)):
            row.addWidget(QLabel(label))
            row.addWidget(combo)
            combo.currentIndexChanged.connect(self._fill_table)
        row.addStretch()
        self.summary_label = QLabel("")
        row.addWidget(self.summary_label)
        self.notes_toggle_button = QPushButton("详情 ▾")
        self.notes_toggle_button.setCheckable(True)
        self.notes_toggle_button.setToolTip("展开或收起需关注的提示（配置读取失败、重名、待重选窗口、待确认种类等）")
        self.notes_toggle_button.toggled.connect(self._toggle_notes_panel)
        self.notes_toggle_button.setVisible(False)
        row.addWidget(self.notes_toggle_button)
        outer.addLayout(row)
        outer.addWidget(self.notes_panel)

        splitter = QSplitter(Qt.Horizontal)
        left = QWidget()
        left_layout = QVBoxLayout(left)
        left_layout.setContentsMargins(0, 0, 0, 0)
        left_layout.setSpacing(3)
        left_header = QLabel("<b>① 输出段</b>（只读清单，选要放置的段）")
        left_header.setToolTip("来自 MemMap 头文件且被源码实际使用的段；选中后点「→」或拖拽到右侧执行区域")
        left_layout.addWidget(left_header)
        self.table = SectionTable()
        self.table.setMinimumHeight(160)
        left_layout.addWidget(self.table, 1)
        splitter.addWidget(left)

        middle = QWidget()
        buttons = QVBoxLayout(middle)
        buttons.setContentsMargins(0, 0, 0, 0)
        buttons.addStretch()
        self.place_button = QPushButton("→")
        self.place_button.setToolTip("放置：把左侧选中的输出段手动放到右侧选中的执行区域（也支持直接拖拽；手动优先于规则）")
        self.place_button.clicked.connect(self.place_selected)
        self.unplace_button = QPushButton("←")
        self.unplace_button.setToolTip("退回：移除左侧选中段的手动放置，恢复由规则决定")
        self.unplace_button.clicked.connect(self.unplace_selected)
        for button in (self.place_button, self.unplace_button):
            button.setFixedWidth(36)
            buttons.addWidget(button)
        buttons.addStretch()
        splitter.addWidget(middle)

        right = QWidget()
        right_layout = QVBoxLayout(right)
        right_layout.setContentsMargins(0, 0, 0, 0)
        right_layout.setSpacing(3)
        right_header = QLabel("<b>② 物理窗口与执行区域</b>（选区域后可放置段或改属性）")
        right_header.setToolTip("芯片定义 YAML 中的物理存储与窗口（只读），以及挂在窗口下的执行区域（可编辑）")
        right_layout.addWidget(right_header)
        self.tree = RegionTree(self)
        self.tree.setMinimumHeight(140)
        right_layout.addWidget(self.tree, 3)
        region_row = QHBoxLayout()
        self.add_region_button = QPushButton("新增执行区域…")
        self.add_region_button.setToolTip("在当前选中的物理窗口上新增一个自定义执行区域（加载区域请在左下角「加载区域…」管理）")
        self.add_region_button.clicked.connect(self._add_region_clicked)
        self.rename_region_button = QPushButton("改名…")
        self.rename_region_button.setToolTip("重命名选中的执行区域（代码引用的必需区域不可改名）")
        self.rename_region_button.clicked.connect(self._rename_region_clicked)
        self.remove_region_button = QPushButton("删除执行区域")
        self.remove_region_button.setToolTip("删除选中的执行区域（必需区域不可删除；加载区域请在左下角「加载区域…」管理）")
        self.remove_region_button.clicked.connect(self._remove_region_clicked)
        for button in (self.add_region_button, self.rename_region_button, self.remove_region_button):
            region_row.addWidget(button)
        region_row.addStretch()
        right_layout.addLayout(region_row)
        right_layout.addWidget(self._build_properties())
        splitter.addWidget(right)
        splitter.setStretchFactor(0, 1)
        splitter.setStretchFactor(2, 1)
        outer.addWidget(splitter, 1)

        self.selection_hint_label = QLabel("")
        self.selection_hint_label.setWordWrap(True)
        self.selection_hint_label.setStyleSheet("color: gray;")
        outer.addWidget(self.selection_hint_label)
        self.table.itemSelectionChanged.connect(self._update_selection_hint)
        self.table.cellClicked.connect(self._on_section_clicked)
        self.tree.currentItemChanged.connect(self._update_selection_hint)

        self.message_label = QLabel("")
        self.message_label.setWordWrap(True)
        outer.addWidget(self.message_label)
        self.message_list = QListWidget()
        self.message_list.setMaximumHeight(90)
        self.message_list.setVisible(False)
        outer.addWidget(self.message_list)
        outer.addLayout(self._build_generation())
        outer.addLayout(self._build_startup_options())

        row = QHBoxLayout()
        self.rules_button = QPushButton("规则…")
        self.rules_button.setToolTip("管理自动放置规则：按列表顺序自上而下匹配，手动放置优先于规则")
        self.rules_button.clicked.connect(self.open_rule_editor)
        row.addWidget(self.rules_button)
        self.loads_button = QPushButton("加载区域…")
        self.loads_button.setToolTip("管理 ROM/Flash 加载区域（存放代码与已初始化数据的掉电初值）")
        self.loads_button.clicked.connect(self.open_load_regions)
        row.addWidget(self.loads_button)
        self.import_button = QPushButton("从链接文件导入…")
        self.import_button.setToolTip("从一个已有的 ADS 链接文件（.scat）导入区域与放置，作为配置的起点（可选）")
        self.import_button.clicked.connect(self._import_clicked)
        row.addWidget(self.import_button)
        row.addStretch()
        self.dirty_label = QLabel("")
        self.dirty_label.setStyleSheet("color: #a65e00;")
        row.addWidget(self.dirty_label)
        self.save_button = QPushButton("保存配置")
        self.save_button.setToolTip("保存配置到 IntegrationProject/linkedFile/memorymap.json（更新 .scat 需另点「生成链接文件…」）")
        self.save_button.clicked.connect(self.save)
        row.addWidget(self.save_button)
        outer.addLayout(row)
        self._update_buttons()

    def _build_properties(self) -> QGroupBox:
        """The properties of the selected execution region: kind, start, size, load region and
        limit alignment, applied together with "应用"."""
        self.props = QGroupBox("执行区域属性")
        grid = QGridLayout(self.props)
        grid.setContentsMargins(8, 6, 8, 6)
        grid.setHorizontalSpacing(10)
        grid.setVerticalSpacing(4)
        grid.setColumnStretch(1, 1)
        grid.setColumnStretch(3, 1)
        self.prop_name = QLabel("")
        self.window_combo = QComboBox()
        self.window_combo.setToolTip("该执行区域所属的芯片物理窗口（随选中区域自动同步；切换后可点「移动到此窗口」或「应用」）")
        self.window_button = QPushButton("移动到此窗口")
        self.window_button.setToolTip("仅将选中的执行区域移动到该窗口，并清除「待重新放置」标记")
        self.window_button.clicked.connect(self._set_window_clicked)
        self.prop_kind = QComboBox()
        self.prop_kind.setToolTip("决定该执行区域允许接收哪类输出段（code←TEXT，const←RODATA，data←DATA，bss/noinit←BSS；stack/reserved 不放段）")
        for kind in KINDS:
            self.prop_kind.addItem(f"{KIND_LABELS[kind]}（{kind}）", kind)
        self.prop_start = QComboBox()
        self.prop_start.setToolTip("定义区域起址方式：接在上一个区域之后（顺序串联）、窗口起点加偏移、或绝对固定地址")
        for mode in START_MODES:
            self.prop_start.addItem(START_LABELS[mode], mode)
        self.prop_start.currentIndexChanged.connect(self._start_mode_changed)
        self.prop_offset = QLineEdit()
        self.prop_offset.setPlaceholderText("十六进制，如 20000")
        self.prop_offset.setToolTip("相对所在物理窗口基址的偏移量（十六进制，如 20000 或 0x20000）")
        self.prop_address = QLineEdit()
        self.prop_address.setPlaceholderText("十六进制，如 30129000")
        self.prop_address.setToolTip("执行区域的绝对起始地址（十六进制，如 30129000 或 0x30129000）")
        self.prop_size = QLineEdit()
        self.prop_size.setPlaceholderText("留空：窗口大小（栈 0x1000）")
        self.prop_size.setToolTip("区域容量上限（十六进制）。留空时按窗口大小或栈默认 0x1000 估算后续区域起址")
        self.prop_load = QComboBox()
        self.prop_load.setToolTip("所属 ROM/Flash 加载区域（用于掉电保存代码与已初始化数据初值；BSS/NOINIT 不占 ROM）")
        self.prop_limit = QLineEdit()
        self.prop_limit.setPlaceholderText(f"2 的幂，缺省 {DEFAULT_LIMIT_ALIGN}")
        self.prop_limit.setToolTip("生成的 *_LIMIT 结束边界对齐字节数，必须是 2 的幂")
        self.prop_apply = QPushButton("应用")
        self.prop_apply.setToolTip("将上方修改应用到当前选中的执行区域（之后别忘了点「保存配置」）")
        self.prop_apply.clicked.connect(self._apply_properties_clicked)

        grid.addWidget(QLabel("区域："), 0, 0, Qt.AlignRight | Qt.AlignVCenter)
        grid.addWidget(self.prop_name, 0, 1, 1, 3)
        win_row = QHBoxLayout()
        win_row.setContentsMargins(0, 0, 0, 0)
        win_row.setSpacing(6)
        win_row.addWidget(self.window_combo, 1)
        win_row.addWidget(self.window_button)
        grid.addWidget(QLabel("所属窗口："), 1, 0, Qt.AlignRight | Qt.AlignVCenter)
        grid.addLayout(win_row, 1, 1, 1, 3)
        grid.addWidget(QLabel("种类："), 2, 0, Qt.AlignRight | Qt.AlignVCenter)
        grid.addWidget(self.prop_kind, 2, 1)
        grid.addWidget(QLabel("起点："), 2, 2, Qt.AlignRight | Qt.AlignVCenter)
        grid.addWidget(self.prop_start, 2, 3)
        grid.addWidget(QLabel("偏移："), 3, 0, Qt.AlignRight | Qt.AlignVCenter)
        grid.addWidget(self.prop_offset, 3, 1)
        grid.addWidget(QLabel("固定地址："), 3, 2, Qt.AlignRight | Qt.AlignVCenter)
        grid.addWidget(self.prop_address, 3, 3)
        grid.addWidget(QLabel("大小："), 4, 0, Qt.AlignRight | Qt.AlignVCenter)
        grid.addWidget(self.prop_size, 4, 1)
        grid.addWidget(QLabel("界限对齐："), 4, 2, Qt.AlignRight | Qt.AlignVCenter)
        grid.addWidget(self.prop_limit, 4, 3)
        grid.addWidget(QLabel("加载区域："), 5, 0, Qt.AlignRight | Qt.AlignVCenter)
        grid.addWidget(self.prop_load, 5, 1)
        grid.addWidget(self.prop_apply, 5, 3, Qt.AlignRight | Qt.AlignVCenter)
        self.tree.currentItemChanged.connect(self._load_properties)
        self._load_properties()
        return self.props

    def _build_generation(self) -> QHBoxLayout:
        """Compiler, the reserve option and "生成链接文件…" (add-linker-file-generation 6.1)."""
        row = QHBoxLayout()
        row.addWidget(QLabel("编译器："))
        self.compiler_combo = QComboBox()
        self.compiler_combo.setToolTip("选择目标链接脚本格式：支持 ADS scatter (Ads/scatter.scat，含启动初始化表) 和 GHS (Ghs/link.ld)")
        for entry in compilers():
            self.compiler_combo.addItem(entry.label if entry.supported else f"{entry.label}（{NOT_YET}）", entry.key)
            index = self.compiler_combo.count() - 1
            if not entry.supported:
                self.compiler_combo.model().item(index).setEnabled(False)
                self.compiler_combo.setItemData(index, entry.reason, Qt.ToolTipRole)
        self.compiler_combo.currentIndexChanged.connect(self._compiler_changed)
        row.addWidget(self.compiler_combo)
        self.reserve_check = QCheckBox("为芯片没有的核写保留区域")
        self.reserve_check.setToolTip("当芯片物理核少于代码模板时，仍为缺失核生成空保留区域，防止启动代码引用未定义符号")
        self.reserve_check.setChecked(True)
        self.reserve_check.toggled.connect(self.set_reserve)
        row.addWidget(self.reserve_check)
        row.addStretch()
        self.generate_button = QPushButton("生成链接文件…")
        self.generate_button.setToolTip("按这里的配置生成链接文件，写入集成工程的 linkedFile 目录；写之前先预览")
        self.generate_button.clicked.connect(self.generate_linker_file)
        row.addWidget(self.generate_button)
        self.open_dir_button = QPushButton("打开所在目录")
        self.open_dir_button.setEnabled(False)
        self.open_dir_button.clicked.connect(self.open_generated_dir)
        row.addWidget(self.open_dir_button)
        return row

    def _build_startup_options(self) -> QHBoxLayout:
        row = QHBoxLayout()
        self.init_tables_check = QCheckBox("同时生成启动初始化表")
        self.init_tables_check.setToolTip("同时生成启动阶段用于清零 BSS 和拷贝 DATA 的初始化表伴随文件")
        self.init_tables_check.toggled.connect(
            lambda on: self._set_generation_option(lf.GENERATE_INIT_TABLES_OPTION, on))
        row.addWidget(self.init_tables_check)
        self.startup_core_spin = QSpinBox()
        self.mode_stack_count_spin = QSpinBox()
        self.startup_core_spin.setToolTip("未指定归属核的共享区域由该核初始化")
        self.mode_stack_count_spin.setToolTip("无模式栈时设为 0，最小栈大小仅保留配置的余量")
        for label, spin, key in (("启动核", self.startup_core_spin, STARTUP_CORE_KEY),
                                 ("模式栈数量", self.mode_stack_count_spin, MODE_STACK_COUNT_KEY)):
            spin.setRange(0, 2147483647)
            spin.valueChanged.connect(lambda value, k=key: self._set_generation_option(k, value))
            row.addWidget(QLabel(label))
            row.addWidget(spin)
        self.startup_button = QPushButton("启动设置…")
        self.startup_button.setToolTip("设置各核的栈与向量、区域初始化及 ADS 预处理参数")
        self.startup_button.clicked.connect(self.open_startup_settings)
        row.addWidget(self.startup_button)
        row.addStretch()
        return row

    def open_startup_settings(self):
        if self.session is None:
            return
        try:
            dialog = StartupSettingsDialog(self.session.config, self.chip_windows(), self)
        except ConfigError as exc:
            self._error(str(exc))
            return
        if dialog.exec() == QDialog.Accepted and dialog.changed:
            self._done("启动设置已更新，请保存配置")
        dialog.deleteLater()

    def _reset_filters(self):
        for combo in (self.module_combo, self.core_combo):
            combo.blockSignals(True)
            combo.clear()
            combo.addItem(ALL, None)
            combo.blockSignals(False)

    # --- input -------------------------------------------------------------------------

    def set_session(self, session):
        self.session = session
        self.refresh()

    def set_result(self, result: Optional[CheckResult]):
        self.result = result
        self._reset_filters()
        if result is not None:
            for module in sorted({m for r in result.rows for m in r.modules}):
                self.module_combo.addItem(module, module)
            cores = {r.core for r in result.rows}
            if None in cores:
                self.core_combo.addItem("无核", NO_CORE)
            for core in sorted(c for c in cores if c is not None):
                self.core_combo.addItem(f"核心 {core}", core)
        self.window_combo.clear()
        for group in group_memories(result.regions if result else []):
            for window in group.windows:
                self.window_combo.addItem(f"{group.name} / {window.name}（{window_attributes(window)}）",
                                          (group.name, window.name))
        self.clear_messages()
        self.refresh()

    def rows(self) -> List[SectionRow]:
        return list(self.result.rows) if self.result is not None else []

    def _region_source(self, name: str) -> str:
        """Where a required region came from, for the "不再需要" explanations."""
        factory = self.factory()
        entry = next((e for e in (factory.layout if factory else []) if e.get("name") == name), None)
        if entry is None:
            return "之前扫描到的代码引用过它"
        note = entry.get("note")
        return "芯片默认布局" + (f"，对应厂商链接脚本 {note}" if note else "")

    def factory(self):
        """The chip's factory data, or None."""
        if self.session is None:
            return None
        prepared = self.session.prepared
        if prepared is not None:
            return prepared.factory
        try:
            return load_factory(getattr(self.session.project, "selected_chip", None) or "")
        except ConfigError as e:
            logger.warning("Factory memory map data unreadable: %s", e)
            return None

    # --- refresh ------------------------------------------------------------------------

    def refresh(self):
        self._placements = self.session.placements(self.rows()) if self.session is not None else {}
        self._fill_notes()
        self._fill_table()
        self._fill_tree()
        self._load_properties()
        self._fill_generation()
        self._update_buttons()
        self._update_selection_hint()

    def open_help(self, tab_index: int = 0) -> MemoryMapHelpDialog:
        if self.help_dialog is None:
            self.help_dialog = MemoryMapHelpDialog(self)
        self.help_dialog.show_tab(tab_index)
        return self.help_dialog

    def _toggle_notes_panel(self, expanded: bool):
        self.notes_panel.setVisible(expanded)
        self._refresh_notes_toggle_text()

    def _refresh_notes_toggle_text(self):
        label = getattr(self, "_notes_summary_text", "详情")
        arrow = "▴" if self.notes_toggle_button.isChecked() else "▾"
        self.notes_toggle_button.setText(f"{label} {arrow}")

    def _on_section_clicked(self, row: int, _column: int):
        """Follow a single left-table click to its target region and properties on the right."""
        if self.session is None:
            return
        if QApplication.keyboardModifiers() & (Qt.ControlModifier | Qt.ShiftModifier):
            return
        if len(self.selected_rows()) != 1:
            return
        cell = self.table.item(row, 0)
        sec = cell.data(Qt.UserRole) if cell is not None else None
        if sec is None:
            return
        placed = self._placements.get(sec.output)
        if placed is None or not placed.target:
            return
        tree_item = self.region_item(placed.target)
        if tree_item is None:
            return
        parent = tree_item.parent()
        while parent is not None:
            parent.setExpanded(True)
            parent = parent.parent()
        self.tree.setCurrentItem(tree_item)
        self.tree.scrollToItem(tree_item)

    def _update_selection_hint(self, *_):
        if self.session is None:
            self.selection_hint_label.setText("")
            return
        rows = self.selected_rows()
        region_name = self.selected_region()
        region = self.session.config.region(region_name) if region_name else None
        if len(rows) == 1:
            row = rows[0]
            placed = self._placements.get(row.output)
            status = placed.status if placed is not None else rl.NOT_PLACED
            if status == rl.NOT_PLACED:
                hint = f"提示：{row.output} 尚未放置——在右侧选同类执行区域后点「→」，或点「规则…」新增匹配规则。"
            elif status == rl.AGAIN:
                hint = f"提示：{row.output} 需重新放置——重新选择兼容区域点「→」，或在右侧修正目标区域。"
            elif status == rl.MANUAL:
                hint = f"提示：{row.output} 为手动放置（优先于规则）——点「←」可恢复由规则决定。"
            else:
                rule_name = f"「{placed.rule}」" if placed and placed.rule else ""
                hint = f"提示：{row.output} 由规则{rule_name}自动放置——如需单独覆盖，在右侧选区域后点「→」。"
        elif len(rows) > 1:
            hint = f"提示：已选 {len(rows)} 个段——在右侧选中执行区域后点「→」可批量手动放置，点「←」恢复规则。"
        elif region is not None and region.origin == NO_LONGER_NEEDED:
            sec_count = sum(
                1 for p in self._placements.values()
                if p.status in (rl.BY_RULE, rl.MANUAL) and p.target == region.name
            )
            if sec_count == 0:
                hint = (f"提示：区域 {region.name} 原本是必需区域（{self._region_source(region.name)}），"
                        f"但本次扫描的源码里没有代码引用 Image$${region.name}$$… 等链接符号，也没有段放入，"
                        f"链接文件里只是空区域；确认无用后可点「删除执行区域」。")
            else:
                hint = f"提示：区域 {region.name} 当前接收 {sec_count} 个输出段（无代码符号强绑定，可编辑/改名或删除）。"
        elif region is not None and region.required:
            hint = f"提示：区域 {region.name} 为代码必需区域，可调整窗口/顺序/属性，但不能删除或改名。"
        else:
            has_pending = any(p.status in (rl.NOT_PLACED, rl.AGAIN) for p in self._placements.values())
            if self.result is None:
                hint = "提示：请先在顶部添加源码/头目录（或「从构建文件导入…」）并点「开始扫描」。"
            elif has_pending:
                hint = "提示：存在未放置或待重新放置的段——可选中段与目标区域点「→」（或拖拽），批量映射请点「规则…」。"
            else:
                hint = "提示：修改配置后先点「保存配置」，再点「生成链接文件…」才会更新「诊断」与「布局」页签。"
        self.selection_hint_label.setText(hint)

    def _fill_notes(self):
        notes = []
        alerts = []
        critical = False
        if self.session is not None:
            if self.session.load_error:
                notes.append(f"内存布局配置无法读取，当前是空配置：{self.session.load_error}")
                alerts.append("配置读取失败")
                critical = True
            if self.session.prepared is not None:
                # Keep only actionable preparation warnings; drop routine boilerplate and
                # bulky no-longer-needed lists (those regions already show a badge in the tree).
                for line in self.session.prepared.notes():
                    if any(k in line for k in ("没有出厂规则", "未经代码核对", "芯片没有这些核")):
                        notes.append(line)
                        if "没有出厂规则" in line:
                            alerts.append("无出厂规则")
                        elif "未经代码核对" in line:
                            alerts.append("默认布局待核对")
                        elif "芯片没有这些核" in line:
                            alerts.append("已裁剪缺失核")
                clashed = self.session.prepared.required.clashed(self.session.config)
                if clashed:
                    notes.append("这些必需区域与你自己的区域重名：" + "、".join(clashed))
                    alerts.append(f"重名 {len(clashed)}")
            again = _again(self.session.config)
            if again:
                notes.append("这些区域所在的窗口与当前芯片对不上，请重新选择窗口：" + "、".join(again))
                alerts.append(f"待重选窗口 {len(again)}")
            unconfirmed = self.session.config.kind_unconfirmed()
            if unconfirmed:
                notes.append("这些区域的种类是导入时猜的，请选中后在属性里确认：" + "、".join(unconfirmed))
                alerts.append(f"待确认种类 {len(unconfirmed)}")
        if self.result is None:
            notes.append(NO_RESULT_NOTE)
        self.notes_label.setText("\n".join(notes))

        self.notes_toggle_button.setVisible(bool(notes))
        if alerts:
            self._notes_summary_text = f"需关注（{'，'.join(alerts)}）"
            self.notes_toggle_button.setStyleSheet("color: #c97a10;")
        else:
            self._notes_summary_text = f"提示（{len(notes)}）"
            self.notes_toggle_button.setStyleSheet("")
        if critical and not self.notes_toggle_button.isChecked():
            self.notes_toggle_button.setChecked(True)
        self._refresh_notes_toggle_text()

    def placement(self, section: str) -> Optional[rl.Placement]:
        return self._placements.get(section)

    def filtered_rows(self) -> List[SectionRow]:
        module, core = self.module_combo.currentData(), self.core_combo.currentData()
        kind, status = self.kind_combo.currentData(), self.status_combo.currentData()
        shown = []
        for row in sorted(self.rows(), key=lambda r: r.output):
            if module is not None and module not in row.modules:
                continue
            if core is not None and row.core != (None if core == NO_CORE else core):
                continue
            if kind is not None and row.kind != kind:
                continue
            placed = self._placements.get(row.output)
            if status is not None and (placed is None or placed.status != status):
                continue
            shown.append(row)
        return shown

    def _fill_table(self, *_):
        selected = set(self.selected_names())
        self.table.setRowCount(0)
        shown = self.filtered_rows()
        self.table.setRowCount(len(shown))
        for index, row in enumerate(shown):
            placed = self._placements.get(row.output)
            status = placed.status if placed is not None else rl.NOT_PLACED
            target = (placed.target or "") if placed is not None else ""
            if placed is not None and placed.rule:
                target_tip = f"规则：{placed.rule}"
            else:
                target_tip = ""
            texts = [row.output, row.kind, "" if row.core is None else str(row.core), "、".join(row.modules),
                     rl.STATUS_LABELS[status], target]
            for column, text in enumerate(texts):
                item = QTableWidgetItem(text)
                if column == 0:
                    item.setData(Qt.UserRole, row)
                if column == 4:
                    if status in STATUS_COLORS:
                        item.setForeground(STATUS_COLORS[status])
                    item.setToolTip(STATUS_TIPS.get(status, ""))
                if column == 5 and target_tip:
                    item.setToolTip(target_tip)
                self.table.setItem(index, column, item)
        self.select_sections([n for n in (r.output for r in shown) if n in selected])
        counts = {s: 0 for s in rl.STATUS_LABELS}
        for placed in self._placements.values():
            counts[placed.status] += 1
        self.summary_label.setText(
            f"输出段 {len(shown)} / {len(self.rows())}；"
            + "，".join(f"{rl.STATUS_LABELS[s]} {counts[s]}" for s in (rl.BY_RULE, rl.MANUAL, rl.NOT_PLACED, rl.AGAIN)))

    def _region_item(self, region, again: set, counts: Dict[str, int], orphan_reason: str = "",
                     previous: Optional[str] = None, window_base: Optional[int] = None,
                     first: bool = False) -> QTreeWidgetItem:
        marks = []
        if region.required and region.origin != NO_LONGER_NEEDED:
            marks.append("必需")
        if region.origin == NO_LONGER_NEEDED and counts.get(region.name, 0) == 0:
            marks.append("不再需要")
        if region.origin == USER:
            marks.append("自定义")
        if region.name in again:
            marks.append("待重新放置")
        if region.name in self.session.config.kind_unconfirmed():
            marks.append(UNCONFIRMED_MARK)
        if orphan_reason:
            marks.append(orphan_reason)
        item = QTreeWidgetItem([region.name, KIND_LABELS.get(region.kind, region.kind), "，".join(marks),
                                str(counts.get(region.name, 0)),
                                start_text(region, previous, window_base, first),
                                "" if region.size is None else f"{region.size:#x}", region.load_region])
        item.setData(0, Qt.UserRole, (REGION, region.name))
        item.setToolTip(0, f"{region.name}：{KIND_LABELS.get(region.kind, region.kind)}，"
                           f"窗口 {region.window or '（未选）'}，对齐 {region.align}，"
                           f"{START_LABELS.get(region.start_mode, region.start_mode)}，界限对齐 {region.limit_align}")
        if region.start_mode == OFFSET or (region.start_mode == FIXED and region.address is not None):
            pass
        elif first:
            item.setToolTip(4, "窗口里的第一个执行区域，从窗口基址开始。")
        elif previous:
            item.setToolTip(4, f"紧接同一窗口里的前一个执行区域 {previous}。\n"
                               + AFTER_TIP.format(align=region.align))
        if marks:
            tip_lines = [f"{m}：{MARK_TIPS[m]}" for m in marks if m in MARK_TIPS]
            if "不再需要" in marks:
                tip_lines.append(f"{region.name} 的来历：{self._region_source(region.name)}")
            if tip_lines:
                item.setToolTip(2, "\n".join(tip_lines))
        if region.name in again or orphan_reason or UNCONFIRMED_MARK in marks:
            item.setForeground(2, QColor(ERROR_COLOR))
        return item

    def _fill_tree(self):
        current = self.selected_region()
        self.tree.clear()
        if self.session is None:
            return
        config = self.session.config
        again = set(_again(config))
        counts: Dict[str, int] = {}
        for placed in self._placements.values():
            if placed.status in (rl.BY_RULE, rl.MANUAL) and placed.target:
                counts[placed.target] = counts.get(placed.target, 0) + 1
        by_window: Dict[str, list] = {}
        for region in config.regions:
            by_window.setdefault(region.window, []).append(region)
        placed_windows = set()
        for group in group_memories(self.result.regions if self.result else []):
            top = QTreeWidgetItem([group.name])
            top.setData(0, Qt.UserRole, ("memory", group.name))
            self.tree.addTopLevelItem(top)
            used = False
            for window in group.windows:
                regions = sorted(by_window.get(window.name, []), key=lambda r: (r.order, r.name))
                placed_windows.add(window.name)
                child = QTreeWidgetItem([f"{window.name}（{window_attributes(window)}）", "", "",
                                         str(sum(counts.get(r.name, 0) for r in regions))])
                child.setData(0, Qt.UserRole, (WINDOW, group.name, window.name))
                top.addChild(child)
                previous = None
                for region in regions:
                    child.addChild(self._region_item(region, again, counts, previous=previous,
                                                     window_base=window.start, first=previous is None))
                    previous = region.name
                child.setExpanded(bool(regions))
                used = used or bool(regions)
            top.setExpanded(used)
        orphans = sorted((r for r in config.regions if r.window not in placed_windows), key=lambda r: r.name)
        if orphans:
            top = QTreeWidgetItem([f"{ORPHAN_GROUP}（{len(orphans)}）"])
            top.setData(0, Qt.UserRole, ("orphans", ""))
            self.tree.addTopLevelItem(top)
            for region in orphans:
                reason = f"窗口 {region.window} 不在芯片上" if region.window else "未选窗口"
                top.addChild(self._region_item(region, again, counts, reason))
            top.setExpanded(True)
        if current:
            self.select_region(current)

    def _update_buttons(self):
        has = self.session is not None
        for button in (self.place_button, self.unplace_button, self.window_button, self.add_region_button,
                       self.rename_region_button, self.remove_region_button, self.rules_button, self.save_button,
                       self.loads_button, self.import_button, self.generate_button, self.compiler_combo,
                       self.reserve_check, self.init_tables_check, self.startup_core_spin,
                       self.mode_stack_count_spin, self.startup_button):
            button.setEnabled(has)
        self.dirty_label.setText("有未保存的改动" if has and self.session.dirty else "")

    # --- selection --------------------------------------------------------------------------

    def selected_rows(self) -> List[SectionRow]:
        found = []
        for index in sorted(self.table.selectionModel().selectedRows(), key=lambda i: i.row()):
            item = self.table.item(index.row(), 0)
            if item is not None:
                found.append(item.data(Qt.UserRole))
        return found

    def selected_names(self) -> List[str]:
        return [r.output for r in self.selected_rows()]

    def select_sections(self, names):
        names = set(names)
        self.table.clearSelection()
        model, selection = self.table.model(), self.table.selectionModel()
        chosen = QItemSelection()
        for index in range(self.table.rowCount()):
            item = self.table.item(index, 0)
            if item is not None and item.data(Qt.UserRole).output in names:
                chosen.select(model.index(index, 0), model.index(index, self.table.columnCount() - 1))
        selection.select(chosen, QItemSelectionModel.Select)

    def region_item(self, name: str) -> Optional[QTreeWidgetItem]:
        stack = [self.tree.topLevelItem(i) for i in range(self.tree.topLevelItemCount())]
        while stack:
            item = stack.pop()
            if RegionTree.region_of(item) == name:
                return item
            stack.extend(item.child(i) for i in range(item.childCount()))
        return None

    def select_region(self, name: str) -> bool:
        item = self.region_item(name)
        if item is not None:
            self.tree.setCurrentItem(item)
        return item is not None

    def selected_region(self) -> Optional[str]:
        return RegionTree.region_of(self.tree.currentItem())

    def selected_window(self):
        """(memory, window) of the selected window, or of the window of the selected region."""
        item = self.tree.currentItem()
        data = item.data(0, Qt.UserRole) if item is not None else None
        if data and data[0] == WINDOW:
            return data[1], data[2]
        if data and data[0] == REGION and item.parent() is not None:
            parent = item.parent().data(0, Qt.UserRole)
            if parent and parent[0] == WINDOW:
                return parent[1], parent[2]
        return None

    # --- messages ------------------------------------------------------------------------------

    def clear_messages(self):
        self.message_label.setText("")
        self.message_list.clear()
        self.message_list.setVisible(False)

    def show_messages(self, heading: str, lines=(), error: bool = True):
        self.message_label.setText(heading)
        self.message_label.setStyleSheet(f"color: {ERROR_COLOR};" if error else "color: #1e7e34;")
        self.message_list.clear()
        self.message_list.addItems(list(lines))
        self.message_list.setVisible(bool(lines))

    def messages(self) -> List[str]:
        return [self.message_list.item(i).text() for i in range(self.message_list.count())]

    # --- placing ---------------------------------------------------------------------------------

    def apply_placement(self, sections: List[str], region: Optional[str]) -> List[str]:
        """The one placing operation: drag, "+" and "−" all come here.

        ``region`` None removes the manual placements of ``sections``; otherwise they are placed
        by hand in ``region``.  Returns the refusals (shown to the user)."""
        if self.session is None or not sections:
            return []
        by_name = {r.output: r for r in self.rows()}
        refused = []
        if region is None:
            manual = [s for s in sections if s in self.session.config.manual]
            self.session.unplace(sections)
            self.refresh()
            if manual:
                self.show_messages(f"已移除 {len(manual)} 个段的手动放置，回到规则的结果", error=False)
            else:
                self.show_messages("选中的段没有手动放置")
        else:
            rows = [by_name[s] for s in sections if s in by_name]
            refused = self.session.place(rows, region)
            self.refresh()
            placed = len(rows) - len(refused)
            if refused:
                self.show_messages(f"放到 {region}：{placed} 个已放置，{len(refused)} 个被拒绝", refused)
            else:
                self.show_messages(f"已把 {placed} 个段手动放到 {region}", error=False)
        self.config_changed.emit()
        return refused

    def place_selected(self) -> List[str]:
        sections, region = self.selected_names(), self.selected_region()
        if not sections:
            self.show_messages("请先在左边选择段")
            return []
        if not region:
            self.show_messages("请先在右边选择一个执行区域")
            return []
        return self.apply_placement(sections, region)

    def unplace_selected(self):
        sections = self.selected_names()
        if not sections:
            self.show_messages("请先在左边选择段")
            return
        self.apply_placement(sections, None)

    def handle_drop(self, mime, item) -> bool:
        region = RegionTree.region_of(item)
        if not region or not mime.hasFormat(MIME):
            return False
        names = [n for n in bytes(mime.data(MIME)).decode("utf-8").split("\n") if n]
        self.apply_placement(names, region)
        return True

    # --- regions -------------------------------------------------------------------------------------

    def _done(self, message: str = "") -> str:
        if self.session is not None:
            self.session.changed()
        self.refresh()
        if message:
            self.show_messages(message, error=False)
        self.config_changed.emit()
        return ""

    def _error(self, message: str) -> str:
        self.show_messages(message)
        return message

    def add_region(self, name: str, kind: str, memory: Optional[str] = None,
                   window: Optional[str] = None) -> str:
        """Add a user region (on the selected window when none is given).  Returns the error, or ''."""
        if self.session is None:
            return self._error("没有打开内存布局配置")
        if window is None:
            memory, window = self.selected_window() or ("", "")
        config = self.session.config
        order = max((r.order for r in config.regions if r.window == window and window), default=0) + 1
        region = ExecRegion(name.strip(), memory or "", window or "", kind, order,
                            align=8 if kind == STACK else 64, origin=USER)
        try:
            config.add_region(region)
        except ConfigError as e:
            return self._error(str(e))
        self._done(f"已新增区域 {region.name}")
        self.select_region(region.name)
        return ""

    def _region_contract_warning(self, old: str, new: Optional[str] = None) -> str:
        if self.result is None or not self.result.needs:
            return ""
        impacts = memmap_symbols.region_change_impacts(old, self.result.needs, new_name=new)
        return "；".join(i.message for i in impacts)

    def remove_region(self, name: str) -> str:
        if self.session is None:
            return self._error("没有打开内存布局配置")
        contract_note = self._region_contract_warning(name, new=None)
        try:
            self.session.config.remove_region(name)
        except ConfigError as e:
            return self._error(str(e))
        msg = f"已删除区域 {name}；放在它里面的段保留，显示为待重新放置"
        if contract_note:
            msg += f"（警告：{contract_note}）"
        return self._done(msg)

    def rename_region(self, old: str, new: str) -> str:
        """Rename a user region; manual placements and rules naming it follow the new name."""
        if self.session is None:
            return self._error("没有打开内存布局配置")
        config = self.session.config
        new = new.strip()
        contract_note = self._region_contract_warning(old, new=new) if new != old else ""
        try:
            config.rename_region(old, new)
        except ConfigError as e:
            return self._error(str(e))
        if new != old:
            for section, target in list(config.manual.items()):
                if target == old:
                    config.manual[section] = new
            for rule in list(config.rules):
                if rule.target == old:
                    rl.change_rule(config, rule.name, target=new)
            again = _again(config)
            if old in again:
                config.options[rl.AGAIN_KEY] = sorted(new if n == old else n for n in again)
        msg = f"已把区域 {old} 改名为 {new}"
        if contract_note:
            msg += f"（警告：{contract_note}）"
        return self._done(msg)

    def set_window(self, region: str, memory: str, window: str) -> str:
        if self.session is None:
            return self._error("没有打开内存布局配置")
        try:
            rl.set_window(self.session.config, region, memory, window)
        except ConfigError as e:
            return self._error(str(e))
        self._done(f"区域 {region} 已放到窗口 {window}")
        self.select_region(region)
        return ""

    def _set_window_clicked(self):
        region, data = self.selected_region(), self.window_combo.currentData()
        if not region:
            self.show_messages("请先在右边选择一个执行区域")
        elif not data:
            self.show_messages("没有可选的窗口（芯片没有内存区域数据，或还没有扫描）")
        else:
            self.set_window(region, *data)

    def _add_region_clicked(self):
        name, ok = QInputDialog.getText(self, "新增执行区域", "执行区域名称（字母、数字、下划线）：")
        if not ok or not name.strip():
            return
        labels = [f"{KIND_LABELS[k]}（{k}）" for k in KINDS]
        label, ok = QInputDialog.getItem(self, "新增执行区域", "种类：", labels, 2, False)
        if ok:
            self.add_region(name, KINDS[labels.index(label)])

    def _rename_region_clicked(self):
        region = self.selected_region()
        if not region:
            self.show_messages("请先在右边选择一个执行区域")
            return
        name, ok = QInputDialog.getText(self, "区域改名", "新名称：", text=region)
        if not ok or not name.strip():
            return
        new_name = name.strip()
        warning = self._region_contract_warning(region, new=new_name) if new_name != region else ""
        if warning:
            answer = QMessageBox.warning(
                self, "链接符号契约警告",
                f"{warning}\n\n确定仍要重命名吗？",
                QMessageBox.Yes | QMessageBox.No, QMessageBox.No,
            )
            if answer != QMessageBox.Yes:
                return
        self.rename_region(region, new_name)

    def _remove_region_clicked(self):
        region = self.selected_region()
        if not region:
            self.show_messages("请先在右边选择一个执行区域")
            return
        warning = self._region_contract_warning(region, new=None)
        if warning:
            answer = QMessageBox.warning(
                self, "链接符号契约警告",
                f"{warning}\n\n确定仍要删除吗？",
                QMessageBox.Yes | QMessageBox.No, QMessageBox.No,
            )
            if answer != QMessageBox.Yes:
                return
        self.remove_region(region)

    # --- region properties (update-linker-generator-authority 5.1) ----------------------------------

    def _load_properties(self, *_):
        """Fill the property form from the selected region (disabled without one)."""
        config = self.session.config if self.session is not None else None
        name = self.selected_region()
        region = config.region(name) if config is not None and name else None
        self.prop_load.clear()
        if config is not None:
            first = (f"（第一个：{config.load_regions[0].name}）" if config.load_regions
                     else f"（缺省：{LOAD_REGION_NAME}）")
            self.prop_load.addItem(first, "")
            for load in config.load_regions:
                self.prop_load.addItem(load.name, load.name)
        self.props.setEnabled(region is not None)
        if region is None:
            self.prop_name.setText("（在上面的树里选择一个执行区域）")
            self.window_combo.setCurrentIndex(-1)
            for edit in (self.prop_offset, self.prop_address, self.prop_size, self.prop_limit):
                edit.clear()
            return
        unconfirmed = region.name in config.kind_unconfirmed()
        self.prop_name.setText(region.name + (f"（{UNCONFIRMED_MARK}：应用即确认）" if unconfirmed else ""))
        # Sync window combo with the selected region (-1 when its window is missing on this chip)
        win_idx = self.window_combo.findData((region.memory, region.window))
        if win_idx < 0 and region.window:
            win_idx = next(
                (i for i in range(self.window_combo.count())
                 if isinstance(self.window_combo.itemData(i), tuple)
                 and self.window_combo.itemData(i)[1] == region.window),
                -1,
            )
        self.window_combo.setCurrentIndex(win_idx)
        self.prop_kind.setCurrentIndex(max(self.prop_kind.findData(region.kind), 0))
        self.prop_kind.setEnabled(not region.required)
        self.prop_kind.setToolTip(
            "必需区域的种类由代码的用法决定，不能改" if region.required
            else "决定该执行区域允许接收哪类输出段（code←TEXT，const←RODATA，data←DATA，bss/noinit←BSS；stack/reserved 不放段）"
        )
        self.prop_start.setCurrentIndex(max(self.prop_start.findData(region.start_mode), 0))
        self.prop_offset.setText(f"{region.offset:#x}" if region.start_mode == OFFSET else "")
        self.prop_address.setText(f"{region.address:#x}" if region.address is not None else "")
        self.prop_size.setText("" if region.size is None else f"{region.size:#x}")
        if region.load_region and self.prop_load.findData(region.load_region) < 0:
            self.prop_load.addItem(f"{region.load_region}（不存在）", region.load_region)
        self.prop_load.setCurrentIndex(max(self.prop_load.findData(region.load_region), 0))
        self.prop_limit.setText(str(region.limit_align))
        self._start_mode_changed()

    def _start_mode_changed(self, *_):
        mode = self.prop_start.currentData()
        self.prop_offset.setEnabled(mode == OFFSET)
        self.prop_address.setEnabled(mode == FIXED)

    def update_region(self, name: str, kind: str, start_mode: str, offset: int = 0,
                      address: Optional[int] = None, size: Optional[int] = None, load_region: str = "",
                      limit_align: int = DEFAULT_LIMIT_ALIGN,
                      target_window: Optional[tuple] = None) -> str:
        """Set every property of region ``name`` at once: all or nothing.  Applying confirms a
        guessed kind.  Returns the error, or ''; doubts (an address outside the window...) are
        shown but do not stop anything."""
        if self.session is None:
            return self._error("没有打开内存布局配置")
        config = self.session.config
        region = config.region(name)
        if region is None:
            return self._error(f"没有区域 {name}")
        before, marked = replace(region), config.kind_unconfirmed()
        again_before = list(config.options.get(rl.AGAIN_KEY, [])) if rl.AGAIN_KEY in config.options else None
        try:
            if target_window is not None and (region.memory, region.window) != tuple(target_window):
                rl.set_window(config, name, *target_window)
            if kind != region.kind or name in marked:
                config.set_kind(name, kind)
            config.set_start(name, start_mode, offset=offset, address=address)
            config.set_size(name, size)
            config.set_load_region(name, load_region)
            config.set_limit_align(name, limit_align)
        except ConfigError as e:
            for key, value in vars(before).items():
                setattr(region, key, value)
            if marked:
                config.options[KIND_UNCONFIRMED_KEY] = marked
            if again_before is None:
                config.options.pop(rl.AGAIN_KEY, None)
            else:
                config.options[rl.AGAIN_KEY] = again_before
            return self._error(str(e))
        if (replace(region) == before and config.kind_unconfirmed() == marked
                and (list(config.options.get(rl.AGAIN_KEY, [])) if rl.AGAIN_KEY in config.options else None) == again_before):
            self.show_messages(f"区域 {name} 没有改动", error=False)
            return ""
        self._done()
        self.select_region(name)
        doubts = [d for d in region_doubts(config, self.result.regions if self.result else [])
                  if d.startswith(f"区域 {name} ")]
        if doubts:
            self.show_messages(f"区域 {name} 已更新，但请核对（生成前也会列出）：", doubts)
        else:
            self.show_messages(f"区域 {name} 已更新", error=False)
        return ""

    def apply_properties(self) -> str:
        """Read the form and apply it to the selected region.  Returns the error, or ''."""
        name = self.selected_region()
        if not name:
            return self._error("请先在右边选择一个执行区域")
        mode = self.prop_start.currentData()
        try:
            offset = parse_hex(self.prop_offset.text(), "偏移") if mode == OFFSET else 0
            address = parse_hex(self.prop_address.text(), "固定地址") if mode == FIXED else None
            size = parse_hex(self.prop_size.text(), "大小") if self.prop_size.text().strip() else None
            limit_text = self.prop_limit.text().strip()
            try:
                limit = int(limit_text, 0) if limit_text else DEFAULT_LIMIT_ALIGN
            except ValueError:
                raise ValueError(f"界限对齐不是数字：{limit_text}")
        except ValueError as e:
            return self._error(str(e))
        win_data = self.window_combo.currentData()
        target_window = tuple(win_data) if isinstance(win_data, (list, tuple)) and len(win_data) == 2 else None
        return self.update_region(name, self.prop_kind.currentData(), mode, offset, address, size,
                                  self.prop_load.currentData() or "", limit, target_window=target_window)

    def _apply_properties_clicked(self):
        self.apply_properties()

    # --- load regions (5.2) ----------------------------------------------------------------------------

    def chip_windows(self) -> list:
        return list(self.result.regions) if self.result is not None else []

    def open_load_regions(self) -> Optional["LoadRegionDialog"]:
        if self.session is None:
            return None
        if self.load_dialog is not None:
            self.load_dialog.close()
        self.load_dialog = LoadRegionDialog(self.session, self.chip_windows(), self)
        self.load_dialog.load_regions_changed.connect(self._load_regions_changed)
        self.load_dialog.show()
        return self.load_dialog

    def _load_regions_changed(self):
        self.refresh()
        self.config_changed.emit()

    # --- importing a linker file (5.3) -----------------------------------------------------------------

    def _import_clicked(self):
        path, _ = QFileDialog.getOpenFileName(self, "从链接文件导入", "",
                                              "ADS 链接文件 (*.scat *.sct);;所有文件 (*)")
        if path:
            self.import_file(path)

    def confirm_import(self, preview: ImportPreview) -> bool:
        """Show the preview; True when the user confirms.  Tests replace this."""
        return ImportPreviewDialog(preview, self).exec() == QDialog.Accepted

    def import_file(self, path: str) -> Optional[ImportPreview]:
        """Preview importing the ADS scatter file at ``path``; on confirmation add what the
        preview lists.  Returns the preview (None when the file could not be read)."""
        if self.session is None:
            self._error("没有打开内存布局配置")
            return None
        if not self.chip_windows():
            self._error("还不知道芯片的存储窗口：先在上方开始扫描，导入要按地址找窗口")
            return None
        try:
            text = Path(path).read_text(encoding="utf-8", errors="replace")
        except OSError as e:
            self._error(f"无法读取 {path}：{e}")
            return None
        preview = preview_import(self.session.config, text, Path(path).name, self.chip_windows())
        if preview.empty:
            self.show_messages(f"{Path(path).name} 里没有可导入的区域或放置",
                               [n.text() for n in preview.not_imported] + preview.skipped_regions)
            return preview
        if not self.confirm_import(preview):
            self.show_messages("已取消导入，配置没有改动", error=False)
            return preview
        skipped = apply_import(self.session.config, preview)
        self._done()
        summary = (f"已从 {Path(path).name} 导入：加载区域 {len(preview.load_regions)} 个，"
                   f"执行区域 {len(preview.regions)} 个，手动放置 {len(preview.placements)} 个")
        lines = list(skipped)
        if preview.unconfirmed:
            lines.append("这些区域的种类是猜的，请在属性里确认：" + "、".join(preview.unconfirmed))
        if preview.not_imported:
            lines.append(f"不能导入的 {len(preview.not_imported)} 项见导入预览")
        self.show_messages(summary, lines, error=False)
        return preview

    # --- generating the linker file (add-linker-file-generation 6.x) ----------------------------------

    def _fill_generation(self):
        if self.session is None:
            return
        config = self.session.config
        with QSignalBlocker(self.compiler_combo):
            key = str(config.options.get("compiler", ADS)).lower()
            index = self.compiler_combo.findData(key)
            self.compiler_combo.setPlaceholderText(f"不支持：{key}" if index < 0 else "")
            self.compiler_combo.setCurrentIndex(index)
        with QSignalBlocker(self.init_tables_check):
            self.init_tables_check.setChecked(bool(config.options.get(lf.GENERATE_INIT_TABLES_OPTION, False)))
        with QSignalBlocker(self.startup_core_spin), QSignalBlocker(self.mode_stack_count_spin):
            self.startup_core_spin.setValue(startup_core(config))
            self.mode_stack_count_spin.setValue(mode_stack_count(config))
        self.reserve_check.blockSignals(True)
        self.reserve_check.setChecked(reserve_missing_cores(self.session.config))
        self.reserve_check.blockSignals(False)
        trimmed = self.session.config.trimmed
        self.reserve_check.setToolTip(
            ("会写成保留区域：" + "、".join(trimmed)) if trimmed else "芯片的核都在，没有要保留的区域")

    def set_reserve(self, on: bool):
        """The reserve option of the configuration (saved with it)."""
        if self.session is None or reserve_missing_cores(self.session.config) == bool(on):
            return
        set_reserve_missing_cores(self.session.config, on)
        self.session.changed()
        self._update_buttons()
        self.config_changed.emit()

    def _set_generation_option(self, key, value):
        if self.session is None or self.session.config.options.get(key) == value:
            return
        self.session.config.options[key] = value
        self.session.changed()
        self._update_buttons()
        self.config_changed.emit()

    def _compiler_changed(self, index):
        if index >= 0:
            self._set_generation_option("compiler", self.compiler_combo.itemData(index))

    def compiler_key(self) -> str:
        if self.compiler_combo.currentIndex() < 0 and self.session is not None:
            return str(self.session.config.options.get("compiler", ""))
        return self.compiler_combo.currentData() or ""

    def confirm_generation(self, generation: lf.Generation, shown: lf.Preview) -> bool:
        """Show what generating would write; True when the user confirms.  Tests replace this."""
        return GenerationPreviewDialog(generation, shown, self).exec() == QDialog.Accepted

    def generate_linker_file(self) -> Optional[Path]:
        """Plan, check, preview and, on confirmation, write the linker file; then self-check it
        against the scan.  Returns the written path, or None (refused, cancelled or failed)."""
        if self.session is None:
            self._error("没有打开内存布局配置")
            return None
        if self.result is None:
            self._error("还没有扫描结果：先在上方开始扫描，生成要用到段和链接符号需求")
            return None
        if self.session.load_error:
            self._error(f"内存布局读取失败，请修复后重新打开或保存有效布局再生成。{self.session.load_error}")
            return None
        base = project_dir(self.session.project)
        if base is None:
            self._error("工程还没有保存位置，无法确定集成工程目录")
            return None
        factory = self.factory()
        physical_to_logical = None
        try:
            from ...core.hardware.ecu_resource_resolver import chip_for_project

            self.session.validate_chip()
            project = self.session.project
            _, chip = chip_for_project(project, strict=True)
            if chip is None and getattr(project, "selected_chip", None):
                raise ConfigError(f"无法读取所选芯片 {project.selected_chip} 的内存窗口，请检查芯片定义")
            if chip is not None and list(chip.memory_regions) != self.chip_windows():
                raise ConfigError("芯片内存窗口与扫描结果不一致，请重新扫描后再生成")
            memory_mode_64bit = False
            if self.session.config.options.get(lf.GENERATE_INIT_TABLES_OPTION):
                from ...generator.startup_inputs import validate_vlinkgen_startup_contract, vlinkgen_64bit_mode

                contract_errors = validate_vlinkgen_startup_contract(project, generate_init_tables=True)
                if contract_errors:
                    self.show_messages(
                        f"无法生成：{len(contract_errors)} 个启动契约冲突，请先解决",
                        contract_errors,
                    )
                    return None
                memory_mode_64bit = vlinkgen_64bit_mode(project)
                if "vBRS" in (getattr(project, "module_managers", None) or {}):
                    from ...generator.platform_gen import resolve_vbrs_inputs

                    working = copy(project)
                    working.memory_map_config = self.session.config
                    ctx = resolve_vbrs_inputs(working)
                    if not ctx or not ctx["cores"]:
                        raise ValueError("vBRS 未提供有效的启动核映射")
                    physical_to_logical = {physical: logical for logical, physical, _, _ in ctx["cores"]}
                    if len(physical_to_logical) != len(ctx["cores"]):
                        raise ValueError("vBRS 物理核编号重复")
            generation = lf.prepare_generation(self.compiler_key(), self.session.config, self.rows(),
                                               self.chip_windows(), self.result.needs,
                                               factory.layout if factory else None,
                                               cores=list(physical_to_logical) if physical_to_logical else None,
                                               physical_to_logical=physical_to_logical,
                                               memory_mode_64bit=memory_mode_64bit)
        except ValueError as e:
            self._error(str(e))
            return None
        if generation.refused:
            self.show_messages(f"无法生成：{len(generation.refusals)} 个问题，请先在配置里改正",
                               generation.refusals)
            return None
        path = lf.target_path(base, generation.compiler)
        shown = lf.preview(path, generation.file.text)
        if not self.confirm_generation(generation, shown):
            self.show_messages("已取消生成，没有写任何文件", error=False)
            return None
        try:
            lf.write_generation_files(base, generation)
        except lf.LinkFileError as e:
            self._error(f"生成失败，请检查已写入的文件和备份：{e}")
            return None
        self.generated_path = path
        self.open_dir_button.setEnabled(True)
        self.linker_generated.emit(str(path))
        scan = self.result
        if generation.companion_files:
            scan = replace(scan, needs=startup_needs(scan.needs, self.session.config, physical_to_logical))
        check = lf.self_check_result(
            generation.file.text,
            scan,
            path.name,
            compiler_key=generation.compiler,
            plan=generation.plan,
        )
        self.last_self_check = check
        self.show_messages(*self_check_lines(path, shown, check, generation.warnings), error=not check.clean)
        return path

    def open_generated_dir(self):
        if self.generated_path is not None:
            QDesktopServices.openUrl(QUrl.fromLocalFile(str(self.generated_path.parent)))

    # --- rules and saving --------------------------------------------------------------------------

    def open_rule_editor(self) -> Optional["RuleEditorDialog"]:
        if self.session is None:
            return None
        if self.rule_editor is not None:
            self.rule_editor.close()
        self.rule_editor = RuleEditorDialog(self.session, self.rows(), self.factory(), self)
        self.rule_editor.rules_changed.connect(self._rules_changed)
        self.rule_editor.show()
        return self.rule_editor

    def _rules_changed(self):
        self.refresh()
        self.config_changed.emit()

    def save(self) -> bool:
        if self.session is None:
            return False
        try:
            path = self.session.save()
        except ConfigError as e:
            self.show_messages(f"保存失败：{e}")
            return False
        self.refresh()
        self.show_messages(f"已保存：{path}", error=False)
        return True


# --- the rule editor ----------------------------------------------------------------------------

class RuleEditorDialog(QDialog):
    """The project's rules in their order (the first matching rule wins)."""

    rules_changed = Signal()
    CORE_ANY = "any"
    KEEP = object()         # set_fields: leave this field as it is

    def __init__(self, session, rows: List[SectionRow], factory=None, parent=None):
        super().__init__(parent)
        self.session, self.rows, self.factory = session, list(rows), factory
        self.setWindowTitle("放置规则")
        self.resize(1000, 640)
        outer = QVBoxLayout(self)
        hint = QLabel("规则按顺序尝试，第一条匹配且目标能接收的规则生效；手动放置优先于所有规则。")
        hint.setWordWrap(True)
        outer.addWidget(hint)
        self.factory_label = QLabel("")
        self.factory_label.setWordWrap(True)
        self.factory_label.setStyleSheet("color: #a65e00;")
        outer.addWidget(self.factory_label)

        self.tree = QTreeWidget()
        self.tree.setHeaderLabels(["#", "名称", "条件", "目标", "来源", "标注", "段数"])
        self.tree.setRootIsDecorated(False)
        for column, width in enumerate((36, 180, 260, 170, 50, 220, 40)):
            self.tree.setColumnWidth(column, width)
        self.tree.currentItemChanged.connect(self._selection_changed)
        outer.addWidget(self.tree, 1)

        row = QHBoxLayout()
        self.up_button = QPushButton("上移")
        self.up_button.clicked.connect(lambda: self.move_selected(-1))
        self.down_button = QPushButton("下移")
        self.down_button.clicked.connect(lambda: self.move_selected(1))
        self.remove_button = QPushButton("删除")
        self.remove_button.clicked.connect(self.remove_selected)
        self.restore_button = QPushButton("恢复出厂规则…")
        self.restore_button.clicked.connect(self.restore_factory)
        for button in (self.up_button, self.down_button, self.remove_button):
            row.addWidget(button)
        row.addStretch()
        row.addWidget(self.restore_button)
        outer.addLayout(row)

        box = QGroupBox("规则内容（条件缺省即不限，所有条件同时满足才匹配）")
        form = QFormLayout(box)
        self.name_edit = QLineEdit()
        form.addRow("名称：", self.name_edit)
        self.target_combo = QComboBox()
        self.target_combo.setEditable(True)
        form.addRow("目标区域：", self.target_combo)
        self.pattern_edit = QLineEdit()
        self.pattern_edit.setPlaceholderText("输出段名通配，如 *_core0（不分大小写）")
        form.addRow("段名：", self.pattern_edit)
        kinds = QHBoxLayout()
        self.kind_checks = {}
        for kind in SECTION_KINDS:
            check = QCheckBox(kind)
            self.kind_checks[kind] = check
            kinds.addWidget(check)
        kinds.addStretch()
        form.addRow("种类：", kinds)
        self.core_combo = QComboBox()
        self.core_combo.addItem("不限", self.CORE_ANY)
        self.core_combo.addItem("无核", None)
        for core in range(4):
            self.core_combo.addItem(f"核心 {core}", core)
        form.addRow("核心：", self.core_combo)
        self.cache_combo = QComboBox()
        self.cache_combo.addItem("不限", None)
        self.cache_combo.addItem("可缓存", True)
        self.cache_combo.addItem("不可缓存", False)
        form.addRow("缓存：", self.cache_combo)
        self.module_edit = QLineEdit()
        form.addRow("模块：", self.module_edit)
        self.note_edit = QLineEdit()
        form.addRow("说明：", self.note_edit)
        buttons = QHBoxLayout()
        self.apply_button = QPushButton("修改所选规则")
        self.apply_button.clicked.connect(self.apply_edit)
        self.add_button = QPushButton("添加为新规则")
        self.add_button.clicked.connect(self.add_from_fields)
        buttons.addWidget(self.apply_button)
        buttons.addWidget(self.add_button)
        buttons.addStretch()
        form.addRow(buttons)
        outer.addWidget(box)

        self.message_label = QLabel("")
        self.message_label.setWordWrap(True)
        outer.addWidget(self.message_label)
        row = QHBoxLayout()
        row.addStretch()
        close = QPushButton("关闭")
        close.clicked.connect(self.close)
        row.addWidget(close)
        outer.addLayout(row)
        self.refill()

    @property
    def config(self):
        return self.session.config

    # --- list -----------------------------------------------------------------------------

    def marks(self, rule: Rule, info: Optional[rl.RuleInfo]) -> List[str]:
        found = []
        if rule.changed:
            original = rule.original or {}
            found.append(f"已修改（原：{match_text(original.get('match', {}))} → {original.get('target', '')}）")
        if info is not None and info.invalid:
            found.append(f"无效：{info.invalid}")
        elif info is not None and info.shadowed:
            found.append("被遮蔽（匹配的段都被前面的规则放置了）")
        return found

    def refill(self):
        current = self.selected_rule()
        self.tree.clear()
        info = rl.rule_info(self.config, self.rows)
        for index, rule in enumerate(self.config.rules):
            entry = info.get(rule.name)
            marks = self.marks(rule, entry)
            item = QTreeWidgetItem([str(index + 1), rule.name, match_text(rule.match), rule.target,
                                    "出厂" if rule.origin == rl.FACTORY else "用户", "；".join(marks),
                                    str(entry.matched if entry else 0)])
            item.setData(0, Qt.UserRole, rule.name)
            item.setToolTip(1, rule.note or rule.name)
            item.setToolTip(5, "；".join(marks))
            if entry is not None and (entry.invalid or entry.shadowed):
                item.setForeground(5, QColor(ERROR_COLOR))
            self.tree.addTopLevelItem(item)
        self.target_combo.blockSignals(True)
        text = self.target_combo.currentText()
        self.target_combo.clear()
        self.target_combo.addItems(sorted(r.name for r in self.config.regions))
        self.target_combo.setCurrentText(text)
        self.target_combo.blockSignals(False)
        notes = []
        if self.factory is None:
            notes.append("这个芯片没有出厂规则")
        elif rl.factory_update_available(self.config, self.factory.version):
            notes.append("出厂规则有更新：工程里的规则没有被覆盖；需要时可以“恢复出厂规则”")
        self.factory_label.setText("\n".join(notes))
        self.factory_label.setVisible(bool(notes))
        self.restore_button.setEnabled(self.factory is not None)
        if current:
            self.select_rule(current)

    def rule_names(self) -> List[str]:
        return [r.name for r in self.config.rules]

    def item_of(self, name: str) -> Optional[QTreeWidgetItem]:
        for i in range(self.tree.topLevelItemCount()):
            if self.tree.topLevelItem(i).data(0, Qt.UserRole) == name:
                return self.tree.topLevelItem(i)
        return None

    def select_rule(self, name: str) -> bool:
        item = self.item_of(name)
        if item is not None:
            self.tree.setCurrentItem(item)
        return item is not None

    def selected_rule(self) -> Optional[str]:
        item = self.tree.currentItem()
        return item.data(0, Qt.UserRole) if item is not None else None

    def _selection_changed(self, *_):
        name = self.selected_rule()
        rule = next((r for r in self.config.rules if r.name == name), None)
        if rule is not None:
            self.load_fields(rule)

    # --- fields ---------------------------------------------------------------------------------

    def load_fields(self, rule: Rule):
        match = rule.match
        self.name_edit.setText(rule.name)
        self.target_combo.setCurrentText(rule.target)
        self.pattern_edit.setText(str(match.get("name", "")))
        kinds = match.get("kind", [])
        kinds = kinds if isinstance(kinds, (list, tuple)) else [kinds]
        for kind, check in self.kind_checks.items():
            check.setChecked(kind in kinds)
        self.core_combo.setCurrentIndex(self.core_combo.findData(match["core"]) if "core" in match else 0)
        self.cache_combo.setCurrentIndex(self.cache_combo.findData(match["cacheable"]) if "cacheable" in match else 0)
        self.module_edit.setText(str(match.get("module", "")))
        self.note_edit.setText(rule.note)

    def set_fields(self, name=None, target=None, pattern=None, kinds=None, core=KEEP,
                   cacheable=KEEP, module=None, note=None):
        """Fill the fields (used by the tests and by callers that build a rule)."""
        if name is not None:
            self.name_edit.setText(name)
        if target is not None:
            self.target_combo.setCurrentText(target)
        if pattern is not None:
            self.pattern_edit.setText(pattern)
        if kinds is not None:
            for kind, check in self.kind_checks.items():
                check.setChecked(kind in kinds)
        if core is not self.KEEP:
            self.core_combo.setCurrentIndex(self.core_combo.findData(core))
        if cacheable is not self.KEEP:
            self.cache_combo.setCurrentIndex(self.cache_combo.findData(cacheable))
        if module is not None:
            self.module_edit.setText(module)
        if note is not None:
            self.note_edit.setText(note)

    def match_from_fields(self) -> dict:
        match = {}
        pattern = self.pattern_edit.text().strip()
        if pattern:
            match["name"] = pattern
        kinds = [k for k, check in self.kind_checks.items() if check.isChecked()]
        if kinds:
            match["kind"] = kinds
        core = self.core_combo.currentData()
        if core != self.CORE_ANY:
            match["core"] = core
        cacheable = self.cache_combo.currentData()
        if cacheable is not None:
            match["cacheable"] = cacheable
        module = self.module_edit.text().strip()
        if module:
            match["module"] = module
        return match

    def _show(self, text: str, error: bool = True) -> str:
        self.message_label.setText(text)
        self.message_label.setStyleSheet(f"color: {ERROR_COLOR};" if error else "color: #1e7e34;")
        return text if error else ""

    def _changed(self, message: str, select: Optional[str] = None) -> str:
        self.session.changed()
        self.refill()
        if select:
            self.select_rule(select)
        self.rules_changed.emit()
        return self._show(message, error=False)

    # --- editing ----------------------------------------------------------------------------------

    def apply_edit(self) -> str:
        """Change the selected rule to the fields.  Returns the error, or ''."""
        name = self.selected_rule()
        if not name:
            return self._show("请先选择一条规则")
        target = self.target_combo.currentText().strip()
        if not target:
            return self._show("目标区域不能为空")
        new_name = self.name_edit.text().strip()
        if new_name and new_name != name:
            return self._show("规则名称不能修改（它用来对照出厂规则）；要换名称请添加为新规则")
        try:
            rl.change_rule(self.config, name, match=self.match_from_fields(), target=target,
                           note=self.note_edit.text().strip())
        except ConfigError as e:
            return self._show(str(e))
        return self._changed(f"已修改规则 {name}", name)

    def add_from_fields(self) -> str:
        """Add the fields as a new rule, at the end.  Returns the error, or ''."""
        name, target = self.name_edit.text().strip(), self.target_combo.currentText().strip()
        if not name or not target:
            return self._show("新规则需要名称和目标区域")
        try:
            rl.add_rule(self.config, Rule(name, self.match_from_fields(), target, note=self.note_edit.text().strip()))
        except ConfigError as e:
            return self._show(str(e))
        return self._changed(f"已添加规则 {name}（在最后，可以上移）", name)

    def move_selected(self, delta: int) -> str:
        name = self.selected_rule()
        if not name:
            return self._show("请先选择一条规则")
        position = self.rule_names().index(name) + delta
        if position < 0 or position >= len(self.config.rules):
            return ""
        rl.move_rule(self.config, name, position)
        return self._changed(f"已移动规则 {name}", name)

    def remove_selected(self) -> str:
        name = self.selected_rule()
        if not name:
            return self._show("请先选择一条规则")
        rl.remove_rule(self.config, name)
        return self._changed(f"已删除规则 {name}")

    # --- restoring the factory rules ----------------------------------------------------------------

    def restore_text(self, preview: rl.RestorePreview) -> str:
        lines = ["恢复出厂规则会把规则列表整体换回出厂的规则，手动放置不受影响。", ""]
        if preview.changed:
            lines.append("会丢失的修改：" + "、".join(preview.changed))
        if preview.added:
            lines.append("会删除的自己添加的规则：" + "、".join(preview.added))
        if preview.removed:
            lines.append("会恢复的已删除出厂规则：" + "、".join(preview.removed))
        lines += ["", "确定恢复吗？"]
        return "\n".join(lines)

    def _confirm(self, text: str) -> bool:
        return QMessageBox.question(self, "恢复出厂规则", text, QMessageBox.Yes | QMessageBox.No,
                                    QMessageBox.No) == QMessageBox.Yes

    def restore_factory(self) -> bool:
        """Show what would be lost, restore only after the user confirms."""
        if self.factory is None:
            self._show("这个芯片没有出厂规则")
            return False
        preview = rl.restore_preview(self.config, self.factory.rules)
        order_same = [r.name for r in self.config.rules] == [r.name for r in self.factory.rules]
        if not preview.any and order_same:
            self._show("规则与出厂规则一致，不需要恢复", error=False)
            return False
        text = self.restore_text(preview)
        if not preview.any:
            text = text.replace("\n\n确定", "\n规则的顺序与出厂不同。\n\n确定")
        if not self._confirm(text):
            self._show("已取消，规则没有变化", error=False)
            return False
        rl.restore_factory(self.config, self.factory.rules)
        self.config.options[rl.FACTORY_VERSION_KEY] = self.factory.version
        self._changed("已恢复出厂规则；手动放置没有变化")
        return True


# --- load regions -------------------------------------------------------------------------------

class LoadRegionDialog(QDialog):
    """The configuration's load regions in their order (update-linker-generator-authority 5.2).

    The order is the order in the linker file; the first load region takes the execution regions
    that name none.  With no load region the generator writes one ``ROM_CODE`` on the first flash
    window, as before.
    """

    load_regions_changed = Signal()

    def __init__(self, session, chip_windows, parent=None):
        super().__init__(parent)
        self.session = session
        self.windows = list(chip_windows)
        self.setWindowTitle("加载区域")
        self.resize(720, 420)
        outer = QVBoxLayout(self)
        hint = QLabel(NO_LOADS_NOTE)
        hint.setWordWrap(True)
        outer.addWidget(hint)

        self.tree = QTreeWidget()
        self.tree.setHeaderLabels(["#", "名称", "窗口", "起始", "大小上限", "执行区域"])
        self.tree.setRootIsDecorated(False)
        for column, width in enumerate((36, 160, 160, 100, 100, 70)):
            self.tree.setColumnWidth(column, width)
        self.tree.currentItemChanged.connect(self._selection_changed)
        outer.addWidget(self.tree, 1)

        form = QFormLayout()
        self.name_edit = QLineEdit()
        self.window_combo = QComboBox()
        for window in sorted(self.windows, key=lambda w: (w.type != "flash", w.start, w.name)):
            self.window_combo.addItem(f"{window.name}（{window.type}，{window.start:#010x}，{window.size:#x}）",
                                      window.name)
        if not self.windows:
            self.window_combo.addItem(NO_CHIP_WINDOWS, "")
        self.size_edit = QLineEdit()
        self.size_edit.setPlaceholderText("十六进制；留空：窗口大小")
        form.addRow("名称：", self.name_edit)
        form.addRow("窗口：", self.window_combo)
        form.addRow("大小上限：", self.size_edit)
        outer.addLayout(form)

        row = QHBoxLayout()
        buttons = (("新增", self.add_from_fields), ("应用修改", self.apply_edit),
                   ("上移", lambda: self.move_selected(-1)), ("下移", lambda: self.move_selected(1)),
                   ("删除", self.remove_selected))
        self.buttons = {}
        for text, slot in buttons:
            button = QPushButton(text)
            button.clicked.connect(slot)
            row.addWidget(button)
            self.buttons[text] = button
        row.addStretch()
        close = QPushButton("关闭")
        close.clicked.connect(self.close)
        row.addWidget(close)
        outer.addLayout(row)
        self.message = QLabel("")
        self.message.setWordWrap(True)
        outer.addWidget(self.message)
        self.refill()

    @property
    def config(self) -> MemoryMapConfig:
        return self.session.config

    def chip_window(self, name: str):
        """The chip window ``name`` (not ``window``: that would hide ``QWidget.window``)."""
        return next((w for w in self.windows if w.name == name), None)

    def names(self) -> List[str]:
        return [l.name for l in self.config.load_regions]

    def refill(self, select: Optional[str] = None):
        select = select or self.selected()
        self.tree.clear()
        counts: Dict[str, int] = {}
        first = self.config.load_regions[0].name if self.config.load_regions else ""
        for region in self.config.regions:
            key = region.load_region or first
            counts[key] = counts.get(key, 0) + 1
        for index, load in enumerate(self.config.load_regions):
            window = self.chip_window(load.window)
            item = QTreeWidgetItem([str(index + 1), load.name,
                                    load.window + ("" if window or not self.windows else "（不在芯片上）"),
                                    f"{window.start:#010x}" if window else "", f"{load.size:#x}",
                                    str(counts.get(load.name, 0))])
            item.setData(0, Qt.UserRole, load.name)
            self.tree.addTopLevelItem(item)
            if load.name == select:
                self.tree.setCurrentItem(item)

    def selected(self) -> Optional[str]:
        item = self.tree.currentItem()
        return item.data(0, Qt.UserRole) if item is not None else None

    def select(self, name: str) -> bool:
        for index in range(self.tree.topLevelItemCount()):
            item = self.tree.topLevelItem(index)
            if item.data(0, Qt.UserRole) == name:
                self.tree.setCurrentItem(item)
                return True
        return False

    def _selection_changed(self, *_):
        load = self.config.load_region(self.selected() or "")
        if load is None:
            return
        self.name_edit.setText(load.name)
        index = self.window_combo.findData(load.window)
        if index >= 0:
            self.window_combo.setCurrentIndex(index)
        self.size_edit.setText(f"{load.size:#x}")

    def set_fields(self, name: Optional[str] = None, window: Optional[str] = None, size: Optional[str] = None):
        if name is not None:
            self.name_edit.setText(name)
        if window is not None:
            self.window_combo.setCurrentIndex(max(self.window_combo.findData(window), 0))
        if size is not None:
            self.size_edit.setText(size)

    def _show(self, text: str, error: bool = True) -> str:
        self.message.setText(text)
        self.message.setStyleSheet(f"color: {ERROR_COLOR};" if error else "color: #1e7e34;")
        return text if error else ""

    def _changed(self, message: str, select: Optional[str] = None) -> str:
        self.session.changed()
        self.refill(select)
        self.load_regions_changed.emit()
        return self._show(message, error=False)

    def _fields(self):
        """(name, window, size) from the form; raises ValueError with the reason."""
        name = self.name_edit.text().strip()
        window_name = self.window_combo.currentData() or ""
        if not window_name:
            raise ValueError("请选择窗口（芯片的存储窗口要先扫描才知道）")
        text = self.size_edit.text().strip()
        if text:
            size = parse_hex(text, "大小上限")
        else:
            window = self.chip_window(window_name)
            size = window.size if window else 0
        return name, window_name, size

    def add_from_fields(self) -> str:
        try:
            name, window, size = self._fields()
            self.config.add_load_region(LoadRegion(name, window, size))
        except (ValueError, ConfigError) as e:
            return self._show(str(e))
        note = "；它是第一个加载区域，没有指定加载区域的执行区域都归它" if len(self.config.load_regions) == 1 else ""
        return self._changed(f"已新增加载区域 {name}{note}", name)

    def apply_edit(self) -> str:
        """Rename the selected load region and move it to the window and size in the form."""
        old = self.selected()
        if not old:
            return self._show("请先选择一个加载区域")
        load = self.config.load_region(old)
        before = (load.name, load.window, load.size)
        try:
            name, window, size = self._fields()
            self.config.change_load_region(old, window, size)
            try:
                self.config.rename_load_region(old, name)
            except ConfigError:
                load.window, load.size = before[1], before[2]
                raise
        except (ValueError, ConfigError) as e:
            return self._show(str(e))
        if (name, window, size) == before:
            return self._show(f"加载区域 {old} 没有改动", error=False)
        renamed = f"（原名 {old}，执行区域跟着改名）" if name != old else ""
        return self._changed(f"已修改加载区域 {name}{renamed}", name)

    def move_selected(self, delta: int) -> str:
        name = self.selected()
        if not name:
            return self._show("请先选择一个加载区域")
        index = self.names().index(name)
        if not 0 <= index + delta < len(self.config.load_regions):
            return self._show("已经到头了")
        self.config.move_load_region(name, index + delta)
        return self._changed(f"已移动加载区域 {name}", name)

    def remove_selected(self) -> str:
        name = self.selected()
        if not name:
            return self._show("请先选择一个加载区域")
        members = [r.name for r in self.config.regions if r.load_region == name]
        self.config.remove_load_region(name)
        rest = self.names()
        where = f"回到第一个加载区域 {rest[0]}" if rest else f"回到缺省的 {LOAD_REGION_NAME}"
        moved = f"；它的 {len(members)} 个执行区域{where}" if members else ""
        return self._changed(f"已删除加载区域 {name}{moved}")


# --- the import preview ------------------------------------------------------------------------------

class ImportPreviewDialog(QDialog):
    """What importing a linker file would do; "导入" adds it, "取消" changes nothing."""

    def __init__(self, preview: ImportPreview, parent=None):
        super().__init__(parent)
        self.setWindowTitle("从链接文件导入：预览")
        self.resize(820, 560)
        outer = QVBoxLayout(self)
        hint = QLabel("导入只新增，不覆盖配置里已有的区域和手动放置，不改规则。"
                      "确认后才写进配置（仍需“保存配置”）。")
        hint.setWordWrap(True)
        outer.addWidget(hint)
        self.text = QPlainTextEdit("\n".join(import_preview_lines(preview)))
        self.text.setReadOnly(True)
        outer.addWidget(self.text, 1)
        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.button(QDialogButtonBox.Ok).setText("导入")
        buttons.button(QDialogButtonBox.Cancel).setText("取消")
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        outer.addWidget(buttons)


# --- the generation preview ----------------------------------------------------------------------------

class GenerationPreviewDialog(QDialog):
    """What generating would write, the warnings, and the text itself; "写入" writes it."""

    def __init__(self, generation, shown, parent=None):
        super().__init__(parent)
        self.setWindowTitle("生成链接文件：预览")
        self.resize(900, 640)
        outer = QVBoxLayout(self)
        self.summary = QPlainTextEdit("\n".join(generation_preview_lines(generation, shown)))
        self.summary.setReadOnly(True)
        self.summary.setMaximumHeight(200)
        outer.addWidget(self.summary)
        outer.addWidget(QLabel("文件内容："))
        self.text = QPlainTextEdit(generation.file.text)
        self.text.setReadOnly(True)
        self.text.setLineWrapMode(QPlainTextEdit.NoWrap)
        outer.addWidget(self.text, 1)
        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        buttons.button(QDialogButtonBox.Ok).setText("写入")
        buttons.button(QDialogButtonBox.Cancel).setText("取消")
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        outer.addWidget(buttons)
