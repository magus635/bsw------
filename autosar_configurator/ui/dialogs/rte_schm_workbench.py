"""5-view RuntimeSystem RTE / SchM Configuration & Generation Workbench."""

import logging
import re
from pathlib import Path
from typing import List, Optional, Tuple

from PySide6.QtCore import Qt, QUrl, Signal
from PySide6.QtGui import QColor, QDesktopServices, QFont, QSyntaxHighlighter, QTextCharFormat
from PySide6.QtWidgets import (
    QAbstractItemView,
    QCheckBox,
    QComboBox,
    QDialog,
    QDialogButtonBox,
    QFileDialog,
    QFrame,
    QGridLayout,
    QGroupBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QMessageBox,
    QPlainTextEdit,
    QPushButton,
    QSplitter,
    QTabWidget,
    QTableWidget,
    QTableWidgetItem,
    QTextBrowser,
    QVBoxLayout,
    QWidget,
)

from ...core.config_manager import PreLockedError
from ...generator.rte.model import RtePreviewFile
from ...generator.rte.workbench_service import (
    BswInstanceRow,
    GENERATION_MODES,
    OPTIMIZATION_MODES,
    RteGenerationSettings,
    RteSchmDiagnostic,
    RteWorkbenchService,
    compute_preview_diff,
)
from .rte_schm_guide_content import (
    FULL_GUIDE_KEY,
    FULL_GUIDE_TITLE,
    GUIDE_TOPICS,
    get_guide_title,
    get_guide_topic,
    resolve_guide_key,
)
from .rte_schm_phase23_tabs import BatchAssistantsTab, DataMappingTab, ServiceMappingTab
from .rte_schm_swc_tab import SwcComponentsTab
from .rte_schm_tabs import (
    BswBehaviorTab,
    BswInstancesTab,
    ExclusiveAreasTab,
    TaskMappingTab,
    _ERROR_COLOR,
    _OK_COLOR,
    _WARN_COLOR,
)

logger = logging.getLogger(__name__)

_STATUS_LABELS = {
    "active": ("活跃 (将生成 SchM)", QColor("#1b7f37")),
    "unloaded": ("未加载 (将跳过)", QColor("#b00020")),
    "unregistered": ("未在 Rte 注册", QColor("#a65e00")),
}

_PREVIEW_STATUS_LABELS = {
    "new": ("新建", QColor("#1b7f37")),
    "updated": ("更新", QColor("#1f5fbf")),
    "unchanged": ("未变化", QColor("#666666")),
    "preserved": ("保留桩文件", QColor("#7a5c00")),
    "overlay": ("工程覆盖层", QColor("#6a1b9a")),
}

_STAGE3_DIAG_CODES = frozenset({
    "MIXED_TASK_PERIOD",
    "EXTENDED_TASK_MISSING_EVENT",
    "DANGLING_OS_EVENT",
    "ACTIVATION_MISSING_SOURCE",
    "DANGLING_OS_ACTIVATION",
    "ACTIVATION_PERIOD_MISMATCH",
    "TASK_MISSING_ACTIVATION",
    "PERIODIC_EVENT_ON_INIT_TASK",
    "MISSING_OS_TASK",
})

_FALLBACK_GUIDE_MD = """# RTE / SchM 配置与生成工作台使用指南

1. **页签 1（ECU 软件组件 SWC）**：Master-Detail 浏览各 SWC 实例的 Ports & Data Mapping、Service Mapping、Runnables & Events、Internal Data (PIM / IRV) 与 ExclusiveAreas，支持从 Composition 自动发现并登记缺失的 SWC 实例。
2. **页签 2（BSW 内核行为 SchM）**：左侧管理 BSW 模块实例同步与状态，右侧联动查看可调度实体（MainFunction）及 SchM 临界区保护机制矩阵。
3. **页签 3（Task 调度映射）**：左侧 OsTask 树展示事件类型徽章（`[DRE]`/`[ModeSw]`/`[Timing]`）及 `RteUsedOsActivation` 激活周期，右侧支持批量分配与顺序调整。
4. **页签 4（批量映射与连接助手）**：全局批处理 SR→`ComSignal` 数据映射与 Service/C-S/Mode 端口连接。
5. **页签 5（生成、输入与诊断）**：查看 `System Description / Input Files` 扫描状态，配置 `RteGeneration` / `RteBswGeneral`，按需执行 **Contract Phase（仅契约头）** 或 **完整 RTE/SchM** 生成，并在诊断列表中直接点击 `⚡` 快速修复按钮（Solving Action）。
6. **保存与撤销**：点击 **确定** 会推入主窗口撤销栈（`Ctrl+Z` / `Cmd+Z`），点击 **取消** 或 **恢复打开前状态** 会一键回滚全部修改与覆盖层。
"""


class CAndDiffHighlighter(QSyntaxHighlighter):
    """Lightweight C/AUTOSAR syntax highlighter with optional unified-diff highlighting mode."""

    def __init__(self, document) -> None:
        super().__init__(document)
        self._diff_mode = False

        self._diff_header_fmt = QTextCharFormat()
        self._diff_header_fmt.setForeground(QColor("#555555"))
        self._diff_header_fmt.setFontWeight(QFont.Bold)

        self._diff_hunk_fmt = QTextCharFormat()
        self._diff_hunk_fmt.setForeground(QColor("#6a1b9a"))
        self._diff_hunk_fmt.setFontWeight(QFont.Bold)

        self._diff_add_fmt = QTextCharFormat()
        self._diff_add_fmt.setForeground(QColor("#1b7f37"))
        self._diff_add_fmt.setBackground(QColor("#e8f5e9"))

        self._diff_del_fmt = QTextCharFormat()
        self._diff_del_fmt.setForeground(QColor("#b00020"))
        self._diff_del_fmt.setBackground(QColor("#ffebee"))

        pp_fmt = QTextCharFormat()
        pp_fmt.setForeground(QColor("#7b1fa2"))
        pp_fmt.setFontWeight(QFont.Bold)

        kw_fmt = QTextCharFormat()
        kw_fmt.setForeground(QColor("#1565c0"))
        kw_fmt.setFontWeight(QFont.Bold)

        str_fmt = QTextCharFormat()
        str_fmt.setForeground(QColor("#a31515"))

        num_fmt = QTextCharFormat()
        num_fmt.setForeground(QColor("#098658"))

        self._comment_fmt = QTextCharFormat()
        self._comment_fmt.setForeground(QColor("#5c7a5c"))
        self._comment_fmt.setFontItalic(True)

        self._c_rules: List[Tuple[re.Pattern, QTextCharFormat]] = [
            (
                re.compile(
                    r"^\s*#\s*(?:include|define|undef|ifdef|ifndef|if|elif|else|endif|error|pragma)\b"
                ),
                pp_fmt,
            ),
            (
                re.compile(
                    r"\b(?:void|const|extern|static|typedef|struct|enum|union|unsigned|signed|"
                    r"int|char|short|long|return|if|else|while|for|FUNC|P2VAR|P2CONST|VAR|CONST|STATIC|INLINE)\b"
                ),
                kw_fmt,
            ),
            (re.compile(r'"[^"\n]*"'), str_fmt),
            (re.compile(r"(?<=#include)\s*<[^>\n]+>"), str_fmt),
            (re.compile(r"\b(?:0x[0-9A-Fa-f]+|[0-9]+[uUlL]*)\b"), num_fmt),
            (re.compile(r"//[^\n]*"), self._comment_fmt),
        ]
        self._block_comment_start = re.compile(r"/\*")
        self._block_comment_end = re.compile(r"\*/")

    def set_diff_mode(self, enabled: bool) -> None:
        if self._diff_mode != enabled:
            self._diff_mode = enabled
            self.rehighlight()

    def highlightBlock(self, text: str) -> None:
        if self._diff_mode:
            self.setCurrentBlockState(0)
            if text.startswith("+++") or text.startswith("---"):
                self.setFormat(0, len(text), self._diff_header_fmt)
            elif text.startswith("@@"):
                self.setFormat(0, len(text), self._diff_hunk_fmt)
            elif text.startswith("+"):
                self.setFormat(0, len(text), self._diff_add_fmt)
            elif text.startswith("-"):
                self.setFormat(0, len(text), self._diff_del_fmt)
            return

        for pattern, fmt in self._c_rules:
            for match in pattern.finditer(text):
                self.setFormat(match.start(), match.end() - match.start(), fmt)

        self.setCurrentBlockState(0)
        start_idx = 0
        if self.previousBlockState() != 1:
            m = self._block_comment_start.search(text)
            start_idx = m.start() if m else -1
        while start_idx >= 0:
            end_m = self._block_comment_end.search(text, start_idx + 2)
            if end_m is not None:
                comment_len = end_m.end() - start_idx
                self.setFormat(start_idx, comment_len, self._comment_fmt)
                next_m = self._block_comment_start.search(text, end_m.end())
                start_idx = next_m.start() if next_m else -1
            else:
                self.setCurrentBlockState(1)
                self.setFormat(start_idx, len(text) - start_idx, self._comment_fmt)
                break


class RteSchmGuideDialog(QDialog):
    """Built-in context-sensitive documentation dialog for ``RteSchmWorkbench``."""

    def __init__(self, parent=None, *, tab_index: Optional[int] = None) -> None:
        super().__init__(parent)
        self.setMinimumSize(900, 680)

        if tab_index is None and parent is not None and hasattr(parent, "current_guide_context"):
            tab_index = parent.current_guide_context()

        initial_key = resolve_guide_key(tab_index)
        self._initial_tab_key: Optional[str] = initial_key if initial_key != FULL_GUIDE_KEY else None
        self.current_guide_key: str = initial_key

        layout = QVBoxLayout(self)

        nav_row = QHBoxLayout()
        nav_row.addWidget(QLabel("说明主题:"))
        self.topic_combo = QComboBox()
        for key, title, _md in GUIDE_TOPICS:
            self.topic_combo.addItem(title, key)
        self.topic_combo.addItem(FULL_GUIDE_TITLE, FULL_GUIDE_KEY)
        self.topic_combo.currentIndexChanged.connect(self._on_topic_combo_changed)
        nav_row.addWidget(self.topic_combo, 1)

        self.full_guide_btn = QPushButton("查看完整手册")
        self.full_guide_btn.clicked.connect(self._on_toggle_full_guide)
        nav_row.addWidget(self.full_guide_btn)
        layout.addLayout(nav_row)

        self.browser = QTextBrowser()
        self.browser.setOpenExternalLinks(True)
        self.browser.document().setDefaultStyleSheet(
            """
            body { color: #1f2328; font-size: 13px; line-height: 1.5; }
            h1 { color: #0969da; font-size: 18px; margin-top: 4px; margin-bottom: 10px; }
            h2 { color: #1f2328; font-size: 15px; margin-top: 14px; margin-bottom: 6px; border-bottom: 1px solid #d0d7de; padding-bottom: 3px; }
            h3 { color: #24292f; font-size: 13.5px; margin-top: 10px; margin-bottom: 4px; }
            table { border-collapse: collapse; margin-top: 6px; margin-bottom: 10px; width: 100%; }
            th { background-color: #f6f8fa; color: #1f2328; font-weight: bold; text-align: left; border: 1px solid #d0d7de; padding: 6px 8px; }
            td { border: 1px solid #d0d7de; padding: 5px 8px; vertical-align: top; }
            pre { background-color: #f6f8fa; border: 1px solid #d0d7de; padding: 8px 10px; font-family: monospace; font-size: 12px; }
            code { background-color: #f6f8fa; font-family: monospace; padding: 1px 3px; }
            blockquote { color: #57606a; border-left: 3px solid #0969da; padding-left: 10px; margin-left: 2px; background-color: #f8fbff; }
            """
        )
        layout.addWidget(self.browser, 1)

        buttons = QDialogButtonBox(QDialogButtonBox.Close)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)

        self.select_guide_key(initial_key)

    def select_guide_key(self, key: str) -> None:
        """Switch displayed documentation to a specific tab topic or the full guide."""
        if key == FULL_GUIDE_KEY:
            target_key = FULL_GUIDE_KEY
            title = FULL_GUIDE_TITLE
            md = self._load_guide_markdown()
        else:
            title, md = get_guide_topic(key)
            if not md:
                target_key = FULL_GUIDE_KEY
                title = FULL_GUIDE_TITLE
                md = self._load_guide_markdown()
            else:
                target_key = key

        self.current_guide_key = target_key
        self.topic_combo.blockSignals(True)
        try:
            idx = self.topic_combo.findData(target_key)
            if idx >= 0:
                self.topic_combo.setCurrentIndex(idx)
        finally:
            self.topic_combo.blockSignals(False)

        self.browser.setMarkdown(md)
        scrollbar = self.browser.verticalScrollBar()
        if scrollbar is not None:
            scrollbar.setValue(0)
        self.setWindowTitle(f"RTE / SchM 工作台使用说明 — {title}")

        if target_key == FULL_GUIDE_KEY:
            if self._initial_tab_key:
                self.full_guide_btn.setText("返回当前页签说明")
                self.full_guide_btn.setEnabled(True)
            else:
                self.full_guide_btn.setText("当前已为完整手册")
                self.full_guide_btn.setEnabled(False)
        else:
            self.full_guide_btn.setText("查看完整手册")
            self.full_guide_btn.setEnabled(True)

    def _on_topic_combo_changed(self, _index: int) -> None:
        key = self.topic_combo.currentData()
        if isinstance(key, str):
            self.select_guide_key(key)

    def _on_toggle_full_guide(self) -> None:
        if self.current_guide_key == FULL_GUIDE_KEY and self._initial_tab_key:
            self.select_guide_key(self._initial_tab_key)
        else:
            self.select_guide_key(FULL_GUIDE_KEY)

    @staticmethod
    def _load_guide_markdown() -> str:
        guide_path = Path(__file__).resolve().parents[3] / "docs" / "RTE_SCHM_WORKBENCH_GUIDE.md"
        if guide_path.is_file():
            try:
                return guide_path.read_text(encoding="utf-8")
            except OSError:
                pass
        return _FALLBACK_GUIDE_MD


class GeneratePreviewTab(QWidget):
    """View 5 (index 4): Input status, RteGeneration/RteBswGeneral options, Contract/Production generation, preview, and diagnostics."""

    config_changed = Signal()
    generation_completed = Signal(object)
    memmap_settings_changed = Signal()
    rescan_inputs_requested = Signal()
    solving_action_requested = Signal(object)

    def __init__(self, service: RteWorkbenchService, parent=None) -> None:
        super().__init__(parent)
        self.service = service
        self._reloading = False
        self._custom_output_dir: Optional[Path] = None
        self._preview_files: List[RtePreviewFile] = []

        outer = QVBoxLayout(self)

        # System Description / Input Files status strip
        self.input_status_bar = QFrame()
        self.input_status_bar.setStyleSheet(
            "QFrame { background-color: #f6f8fa; border: 1px solid #d0d7de; border-radius: 4px; }"
        )
        in_row = QHBoxLayout(self.input_status_bar)
        in_row.setContentsMargins(8, 4, 8, 4)
        self.input_status_label = QLabel("")
        self.input_status_label.setStyleSheet("border: none; color: #1f2328;")
        in_row.addWidget(self.input_status_label, 1)
        self.rescan_inputs_btn = QPushButton("重新扫描输入文件")
        self.rescan_inputs_btn.setToolTip("重新扫描 system/**/*.arxml、SWC 模型及 BSW InternalBehavior 文件")
        self.rescan_inputs_btn.clicked.connect(lambda: self.rescan_inputs_requested.emit())
        in_row.addWidget(self.rescan_inputs_btn)
        outer.addWidget(self.input_status_bar)

        # RteGeneration & RteBswGeneral option groups
        rte_gen_box = QGroupBox("RteGeneration — 代码生成与多核选项")
        grid = QGridLayout(rte_gen_box)

        self.chk_multi_core = QCheckBox("RteEnableMultiCore (多核支持)")
        self.chk_disable_init_mem = QCheckBox("RteDisableRteInitMemory (禁用 Rte_InitMemory)")
        self.chk_mem_prot = QCheckBox("RteEnableMemoryProtection (内存保护)")
        self.chk_det = QCheckBox("RteDevErrorDetect (DET 开发错误检测)")
        self.chk_det_uninit = QCheckBox("RteDevErrorDetectUninit (未初始化检测)")
        self.chk_vfb_trace = QCheckBox("RteVfbTraceEnabled (VFB 跟踪)")

        self.combo_gen_mode = QComboBox()
        for mode in GENERATION_MODES:
            self.combo_gen_mode.addItem(mode, mode)

        self.combo_opt_mode = QComboBox()
        for mode in OPTIMIZATION_MODES:
            self.combo_opt_mode.addItem(mode, mode)

        grid.addWidget(self.chk_multi_core, 0, 0)
        grid.addWidget(self.chk_disable_init_mem, 0, 1)
        grid.addWidget(self.chk_mem_prot, 0, 2)
        grid.addWidget(self.chk_det, 1, 0)
        grid.addWidget(self.chk_det_uninit, 1, 1)
        grid.addWidget(self.chk_vfb_trace, 1, 2)

        mode_row = QHBoxLayout()
        mode_row.addWidget(QLabel("RteGenerationMode："))
        mode_row.addWidget(self.combo_gen_mode)
        grid.addLayout(mode_row, 2, 0)

        opt_row = QHBoxLayout()
        opt_row.addWidget(QLabel("RteOptimizationMode："))
        opt_row.addWidget(self.combo_opt_mode)
        grid.addLayout(opt_row, 2, 1)
        outer.addWidget(rte_gen_box)

        bsw_gen_box = QGroupBox("RteBswGeneral — BSW / SchM 选项")
        bsw_row = QHBoxLayout(bsw_gen_box)
        self.chk_schm_version_info = QCheckBox("RteSchMVersionInfoApi (SchM 版本查询 API)")
        bsw_row.addWidget(self.chk_schm_version_info)
        bsw_row.addStretch()
        outer.addWidget(bsw_gen_box)

        for chk in (self.chk_multi_core, self.chk_disable_init_mem):
            chk.stateChanged.connect(lambda _s=None: self._on_setting_edited(affect_preview=True))
        for chk in (
            self.chk_mem_prot,
            self.chk_det,
            self.chk_det_uninit,
            self.chk_vfb_trace,
            self.chk_schm_version_info,
        ):
            chk.stateChanged.connect(lambda _s=None: self._on_setting_edited(affect_preview=False))
        self.combo_gen_mode.currentIndexChanged.connect(
            lambda _i=None: self._on_setting_edited(affect_preview=False)
        )
        self.combo_opt_mode.currentIndexChanged.connect(
            lambda _i=None: self._on_setting_edited(affect_preview=False)
        )

        # Output options bar
        opt_bar = QHBoxLayout()
        self.output_dir_label = QLabel("")
        opt_bar.addWidget(self.output_dir_label, 1)

        self.browse_dir_btn = QPushButton("切换目录...")
        self.browse_dir_btn.clicked.connect(self._on_browse_dir)
        opt_bar.addWidget(self.browse_dir_btn)

        self.chk_type_stub = QCheckBox("生成 Rte_Type.h")
        self.chk_type_stub.setChecked(True)
        self.chk_type_stub.stateChanged.connect(lambda: self.refresh_preview())
        opt_bar.addWidget(self.chk_type_stub)

        self.chk_phase2_3 = QCheckBox("包含 SWC 契约与调度源码")
        self.chk_phase2_3.setChecked(True)
        self.chk_phase2_3.setToolTip("同时生成 Components/Rte_<Swc>.h、Rte_Type.h 完整定义、Rte.c 与按核划分的 Rte_<OsApp>.c")
        self.chk_phase2_3.stateChanged.connect(lambda: self.refresh_preview())
        opt_bar.addWidget(self.chk_phase2_3)

        self.chk_contract_preview = QCheckBox("仅预览契约头 (Contract Phase)")
        self.chk_contract_preview.setChecked(False)
        self.chk_contract_preview.stateChanged.connect(lambda: self.refresh_preview())
        opt_bar.addWidget(self.chk_contract_preview)

        self.chk_apply_overlay = QCheckBox("应用 templates/Rte/ 覆盖层")
        self.chk_apply_overlay.setChecked(True)
        self.chk_apply_overlay.stateChanged.connect(lambda: self.refresh_preview())
        opt_bar.addWidget(self.chk_apply_overlay)

        self.chk_force = QCheckBox("强制覆写未变更文件")
        self.chk_force.setChecked(False)
        opt_bar.addWidget(self.chk_force)
        outer.addLayout(opt_bar)

        # Generation actions bar
        gen_bar = QHBoxLayout()
        self.refresh_btn = QPushButton("刷新预览")
        self.refresh_btn.clicked.connect(lambda: self.refresh_preview())
        gen_bar.addWidget(self.refresh_btn)

        self.contract_gen_btn = QPushButton("仅生成 SWC 契约头 (Contract Phase)")
        self.contract_gen_btn.setToolTip(
            "仅渲染 Components/Rte_<Swc>*.h、Rte_Type.h 与 Rte_DataHandleType.h，不生成/覆写 Rte.c 或 Rte_<OsApp>.c"
        )
        self.contract_gen_btn.clicked.connect(lambda: self._on_generate(contract_only=True))
        gen_bar.addWidget(self.contract_gen_btn)

        self.generate_btn = QPushButton("生成完整 RTE / SchM")
        self.generate_btn.clicked.connect(lambda: self._on_generate(contract_only=False))
        gen_bar.addWidget(self.generate_btn)

        self.open_dir_btn = QPushButton("打开输出目录")
        self.open_dir_btn.clicked.connect(self._on_open_dir)
        gen_bar.addWidget(self.open_dir_btn)

        self.check_memmap_btn = QPushButton("在内存映射工作台中校验")
        self.check_memmap_btn.setToolTip("打开内存映射工作台扫描生成的 SchM_*.h / Rte_*.h 与 MemMap.h 段定义")
        self.check_memmap_btn.clicked.connect(self._on_check_memmap)
        gen_bar.addWidget(self.check_memmap_btn)
        gen_bar.addStretch()
        outer.addLayout(gen_bar)

        # Preview & diagnostics splitter
        splitter = QSplitter(Qt.Horizontal)

        left = QWidget()
        left_layout = QVBoxLayout(left)
        left_layout.setContentsMargins(0, 0, 0, 0)
        left_layout.addWidget(QLabel("输出文件清单"))

        self.files_table = QTableWidget(0, 3)
        self.files_table.setHorizontalHeaderLabels(["文件名", "状态", "来源"])
        self.files_table.verticalHeader().setVisible(False)
        self.files_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.files_table.setSelectionMode(QAbstractItemView.SingleSelection)
        self.files_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        f_header = self.files_table.horizontalHeader()
        f_header.setSectionResizeMode(QHeaderView.Interactive)
        self.files_table.setColumnWidth(0, 210)
        self.files_table.setColumnWidth(1, 95)
        self.files_table.setColumnWidth(2, 75)
        self.files_table.itemSelectionChanged.connect(self._on_file_selected)
        left_layout.addWidget(self.files_table, 2)

        left_layout.addWidget(QLabel("模型诊断、告警与快速修复 (Solving Actions)"))
        self.diag_table = QTableWidget(0, 4)
        self.diag_table.setHorizontalHeaderLabels(["级别", "诊断代码", "诊断说明", "快速修复"])
        self.diag_table.verticalHeader().setVisible(False)
        self.diag_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.diag_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.diag_table.setAlternatingRowColors(True)
        dhdr = self.diag_table.horizontalHeader()
        dhdr.setSectionResizeMode(QHeaderView.Interactive)
        dhdr.setSectionResizeMode(2, QHeaderView.Stretch)
        self.diag_table.setColumnWidth(0, 55)
        self.diag_table.setColumnWidth(1, 165)
        self.diag_table.setColumnWidth(3, 145)
        left_layout.addWidget(self.diag_table, 2)
        splitter.addWidget(left)

        right = QWidget()
        right_layout = QVBoxLayout(right)
        right_layout.setContentsMargins(0, 0, 0, 0)
        preview_header = QHBoxLayout()
        self.preview_path_label = QLabel("请选择左侧文件预览生成内容")
        self.preview_path_label.setStyleSheet("color: gray;")
        preview_header.addWidget(self.preview_path_label, 1)
        self.chk_diff_mode = QCheckBox("仅看差异 (Diff)")
        self.chk_diff_mode.setChecked(False)
        self.chk_diff_mode.stateChanged.connect(self._on_diff_mode_toggled)
        preview_header.addWidget(self.chk_diff_mode)
        right_layout.addLayout(preview_header)

        self.preview_edit = QPlainTextEdit()
        self.preview_edit.setReadOnly(True)
        mono = QFont("Menlo")
        mono.setStyleHint(QFont.Monospace)
        mono.setPointSize(11)
        self.preview_edit.setFont(mono)
        self.preview_highlighter = CAndDiffHighlighter(self.preview_edit.document())
        right_layout.addWidget(self.preview_edit, 1)
        splitter.addWidget(right)

        splitter.setSizes([540, 620])
        outer.addWidget(splitter, 1)

        self.reload()

    def reload(self) -> None:
        self._load_settings()
        self._refresh_input_status()
        self.refresh_preview()

    def _refresh_input_status(self) -> None:
        st = self.service.get_system_input_status()
        if st.system_dir_exists:
            self.input_status_label.setText(
                f"Input Files: system/ 已加载 | {st.arxml_file_count} 个 ARXML | "
                f"SWC 类型 {st.swc_type_count} | 原型 {st.swc_prototype_count} "
                f"(已登记 {st.registered_swc_count} / 未登记 {st.unregistered_swc_count}) | "
                f"IB 模块 {st.ib_module_count}"
            )
            self.input_status_label.setStyleSheet("border: none; color: #1f2328;")
        else:
            self.input_status_label.setText(
                f"⚠️ Input Files: 未检测到 system/ 目录（ARXML 0；IB 模块 {st.ib_module_count}）"
            )
            self.input_status_label.setStyleSheet("border: none; color: #a65e00;")

    def _load_settings(self) -> None:
        self._reloading = True
        try:
            s = self.service.read_rte_generation_settings()
            self.chk_multi_core.setChecked(s.enable_multi_core)
            self.chk_mem_prot.setChecked(s.enable_memory_protection)
            self.chk_det.setChecked(s.dev_error_detect)
            self.chk_det_uninit.setChecked(s.dev_error_detect_uninit)
            self.chk_disable_init_mem.setChecked(s.disable_rte_init_memory)
            self.chk_vfb_trace.setChecked(s.vfb_trace_enabled)
            self.chk_schm_version_info.setChecked(s.schm_version_info_api)

            if self.combo_gen_mode.findData(s.generation_mode) < 0:
                self.combo_gen_mode.addItem(s.generation_mode, s.generation_mode)
            self.combo_gen_mode.setCurrentIndex(self.combo_gen_mode.findData(s.generation_mode))

            if self.combo_opt_mode.findData(s.optimization_mode) < 0:
                self.combo_opt_mode.addItem(s.optimization_mode, s.optimization_mode)
            self.combo_opt_mode.setCurrentIndex(self.combo_opt_mode.findData(s.optimization_mode))
        finally:
            self._reloading = False

    def _collect_settings(self) -> RteGenerationSettings:
        return RteGenerationSettings(
            enable_multi_core=self.chk_multi_core.isChecked(),
            enable_memory_protection=self.chk_mem_prot.isChecked(),
            dev_error_detect=self.chk_det.isChecked(),
            dev_error_detect_uninit=self.chk_det_uninit.isChecked(),
            disable_rte_init_memory=self.chk_disable_init_mem.isChecked(),
            vfb_trace_enabled=self.chk_vfb_trace.isChecked(),
            schm_version_info_api=self.chk_schm_version_info.isChecked(),
            generation_mode=self.combo_gen_mode.currentData() or self.combo_gen_mode.currentText(),
            optimization_mode=self.combo_opt_mode.currentData() or self.combo_opt_mode.currentText(),
        )

    def _on_setting_edited(self, *, affect_preview: bool = True) -> None:
        if self._reloading:
            return
        try:
            self.service.update_rte_generation_settings(self._collect_settings())
        except PreLockedError as exc:
            QMessageBox.warning(
                self,
                "受基线 Pre 锁保护",
                f"无法修改全局配置参数：\n{exc}\n\n请先在主界面属性面板中解锁对应 Pre 项。",
            )
            self._load_settings()
            return
        if affect_preview:
            self.refresh_preview()
        self.config_changed.emit()

    def _effective_output_root(self) -> Path:
        if self._custom_output_dir is not None:
            return self._custom_output_dir
        default_dir, _, _, _ = self.service.default_output_layout()
        return default_dir

    def refresh_preview(self) -> None:
        self._refresh_input_status()
        _, is_flat, _, _ = self.service.default_output_layout()
        out_root = self._effective_output_root()
        target_inc = out_root / ("include" if is_flat else "Rte/include")
        layout_label = "flat" if is_flat else "per-module"
        self.output_dir_label.setText(f"输出目录 ({layout_label})：{target_inc}")

        prev_filename: Optional[str] = None
        cur_row = self.files_table.currentRow()
        if 0 <= cur_row < len(self._preview_files):
            prev_filename = self._preview_files[cur_row].filename

        contract_only = self.chk_contract_preview.isChecked()
        files, report = self.service.preview_generation(
            output_dir=out_root,
            flat=is_flat,
            generate_type_stub=self.chk_type_stub.isChecked(),
            include_phase2_3=self.chk_phase2_3.isChecked(),
            apply_overlay=self.chk_apply_overlay.isChecked(),
            contract_only=contract_only,
        )
        self._preview_files = files

        self.files_table.setRowCount(len(files))
        reselect_row = 0 if files else -1
        for r_idx, pf in enumerate(files):
            name_item = QTableWidgetItem(pf.filename)
            name_item.setData(Qt.UserRole, pf)
            self.files_table.setItem(r_idx, 0, name_item)

            st_text, st_color = _PREVIEW_STATUS_LABELS.get(pf.status, (pf.status, QColor("black")))
            st_item = QTableWidgetItem(st_text)
            st_item.setForeground(st_color)
            self.files_table.setItem(r_idx, 1, st_item)

            self.files_table.setItem(r_idx, 2, QTableWidgetItem(pf.source))
            if prev_filename and pf.filename == prev_filename:
                reselect_row = r_idx

        diags = list(self.service.collect_diagnostics())
        seen_msgs = {d.message for d in diags}
        for err in report.errors:
            if err not in seen_msgs:
                seen_msgs.add(err)
                diags.insert(
                    0,
                    RteSchmDiagnostic(
                        severity="error",
                        code="GEN_ERROR",
                        message=err,
                        container_path="/Rte",
                    ),
                )
        for warn in report.warnings:
            if warn not in seen_msgs:
                seen_msgs.add(warn)
                diags.append(
                    RteSchmDiagnostic(
                        severity="warning",
                        code="GEN_WARNING",
                        message=warn,
                        container_path="/Rte",
                    ),
                )

        self.diag_table.setRowCount(0)
        if not diags:
            self.diag_table.setRowCount(1)
            ok_it = QTableWidgetItem("OK")
            ok_it.setForeground(_OK_COLOR)
            self.diag_table.setItem(0, 0, ok_it)
            self.diag_table.setItem(0, 1, QTableWidgetItem("-"))
            msg_it = QTableWidgetItem("校验通过：无错误或告警")
            msg_it.setForeground(_OK_COLOR)
            self.diag_table.setItem(0, 2, msg_it)
            self.diag_table.setItem(0, 3, QTableWidgetItem("-"))
        else:
            self.diag_table.setRowCount(len(diags))
            for r_idx, d in enumerate(diags):
                sev_up = (d.severity or "info").upper()
                sev_col = (
                    _ERROR_COLOR
                    if sev_up == "ERROR"
                    else (_WARN_COLOR if sev_up == "WARNING" else QColor("#1f5fbf"))
                )
                sev_it = QTableWidgetItem(sev_up)
                sev_it.setForeground(sev_col)
                self.diag_table.setItem(r_idx, 0, sev_it)
                self.diag_table.setItem(r_idx, 1, QTableWidgetItem(d.code))
                msg_it = QTableWidgetItem(d.message)
                if d.suggested_fix:
                    msg_it.setToolTip(d.suggested_fix)
                self.diag_table.setItem(r_idx, 2, msg_it)
                if d.solving_action_id:
                    btn = QPushButton(d.solving_action_label or "⚡ 修复")
                    btn.setToolTip(d.suggested_fix or d.message)
                    btn.clicked.connect(lambda _chk=False, diag=d: self.solving_action_requested.emit(diag))
                    self.diag_table.setCellWidget(r_idx, 3, btn)
                else:
                    self.diag_table.setItem(r_idx, 3, QTableWidgetItem("-"))

        can_generate = not report.errors
        self.generate_btn.setEnabled(can_generate)
        self.contract_gen_btn.setEnabled(can_generate)
        if reselect_row >= 0:
            self.files_table.selectRow(reselect_row)
            self._show_preview_row(reselect_row)
        else:
            self.preview_path_label.setText("无预览文件")
            self.preview_edit.clear()

    def _on_file_selected(self) -> None:
        r_idx = self.files_table.currentRow()
        if r_idx >= 0:
            self._show_preview_row(r_idx)

    def _on_diff_mode_toggled(self, _state=None) -> None:
        r_idx = self.files_table.currentRow()
        if 0 <= r_idx < len(self._preview_files):
            self._show_preview_row(r_idx)
        else:
            self.preview_highlighter.set_diff_mode(self.chk_diff_mode.isChecked())

    def _show_preview_row(self, row_idx: int) -> None:
        if not (0 <= row_idx < len(self._preview_files)):
            return
        pf = self._preview_files[row_idx]
        diff_mode = self.chk_diff_mode.isChecked()
        self.preview_highlighter.set_diff_mode(diff_mode)
        if diff_mode:
            self.preview_path_label.setText(f"[Diff] {pf.target_path} ({pf.status} / {pf.source})")
            self.preview_edit.setPlainText(compute_preview_diff(pf))
        else:
            self.preview_path_label.setText(f"{pf.target_path} ({pf.status} / {pf.source})")
            self.preview_edit.setPlainText(pf.content)

    def _on_browse_dir(self) -> None:
        chosen = QFileDialog.getExistingDirectory(
            self,
            "选择 RTE / SchM 生成输出目录",
            str(self._effective_output_root()),
        )
        if chosen:
            self._custom_output_dir = Path(chosen)
            self.refresh_preview()

    def _on_generate(self, *, contract_only: bool = False) -> None:
        out_root = self._effective_output_root()
        ok, report, detail = self.service.run_generation(
            output_dir=out_root,
            generate_type_stub=self.chk_type_stub.isChecked(),
            include_phase2_3=self.chk_phase2_3.isChecked(),
            force=self.chk_force.isChecked(),
            apply_overlay=self.chk_apply_overlay.isChecked(),
            contract_only=contract_only,
        )
        self.refresh_preview()
        title_prefix = "SWC 契约头 (Contract Phase)" if contract_only else "RTE / SchM"
        if not ok:
            QMessageBox.critical(
                self,
                f"{title_prefix} 生成失败",
                f"生成失败：\n{detail or '; '.join(report.errors)}",
            )
            return
        self.generation_completed.emit(report)
        QMessageBox.information(
            self,
            f"{title_prefix} 生成完成",
            f"生成成功！\n写入 {len(report.generated_files)} 个文件，未变 {len(report.unchanged_files)} 个，保留桩 {len(report.preserved_files)} 个。"
            + (f"\n\n提示：{detail}" if detail else ""),
        )

    def _on_open_dir(self) -> None:
        _, is_flat, _, _ = self.service.default_output_layout()
        target = self._effective_output_root() / ("include" if is_flat else "Rte/include")
        if not target.exists():
            target = self._effective_output_root()
        if not target.exists():
            QMessageBox.information(self, "打开输出目录", f"输出目录尚未生成：\n{target}")
            return
        QDesktopServices.openUrl(QUrl.fromLocalFile(str(target)))

    def _on_check_memmap(self) -> None:
        out_root = self._effective_output_root()
        if not out_root.is_dir():
            QMessageBox.information(
                self,
                "内存映射校验",
                f"目标输出目录尚未生成：\n{out_root}\n\n请先生成头文件后再校验。",
            )
            return
        from .memory_map_workbench import MemoryMapWorkbench

        dlg = MemoryMapWorkbench(self.service.project, parent=self, auto_scan=True)
        if self._custom_output_dir is not None:
            default_dir, _, _, _ = self.service.default_output_layout()
            if self._custom_output_dir.resolve() != default_dir.resolve():
                dlg.source_dirs.add(str(self._custom_output_dir))
        dlg.settings_changed.connect(self.memmap_settings_changed.emit)
        dlg.exec()


class RteSchmWorkbench(QDialog):
    """5-view RuntimeSystem RTE / SchM configuration and generation workbench."""

    config_changed = Signal()
    live_edit_committed = Signal(object, object, str)
    generation_completed = Signal(object)
    memmap_settings_changed = Signal()

    def __init__(self, project, parent=None, *, embedded: bool = False) -> None:
        super().__init__(parent)
        self.project = project
        self.service = RteWorkbenchService(project)
        self.initial_snapshot = self.service.capture_snapshot()
        self._last_committed_snapshot = self.initial_snapshot
        self._embedded = False
        self._reloading_from_external = False
        self.has_edits = False
        self._dirty_tabs = set()

        self.setWindowTitle("RTE / SchM 配置与生成工作台")
        self.resize(1240, 790)

        root = QVBoxLayout(self)

        header = QHBoxLayout()
        proj_name = getattr(project, "name", "Project")
        self.header_summary_label = QLabel(f"工程：{proj_name}")
        header.addWidget(self.header_summary_label, 1)

        active_var = getattr(project, "active_variant", None)
        self.variant_notice_label = QLabel()
        self.variant_notice_label.setStyleSheet("color: #a65e00; font-weight: bold;")
        if active_var and active_var != "Default":
            self.variant_notice_label.setText(f"当前变体：{active_var}（工作台修改作用于基础层）")
        else:
            self.variant_notice_label.hide()
        header.addWidget(self.variant_notice_label)

        self.reload_ib_btn = QPushButton("重新扫描 IB / SWC")
        self.reload_ib_btn.clicked.connect(lambda: self.reload_all(rescan_ib=True))
        header.addWidget(self.reload_ib_btn)
        root.addLayout(header)

        self.health_bar = QFrame()
        self.health_bar.setStyleSheet(
            "QFrame { background-color: #f6f8fa; border: 1px solid #d0d7de; border-radius: 4px; }"
        )
        hb_layout = QHBoxLayout(self.health_bar)
        hb_layout.setContentsMargins(8, 4, 8, 4)
        hb_layout.setSpacing(6)
        hb_title = QLabel("健康检查：")
        hb_title.setStyleSheet("font-weight: bold; border: none;")
        hb_layout.addWidget(hb_title)

        self.health_ok_label = QLabel("✅ 当前配置健康，可直接预览并生成头文件")
        self.health_ok_label.setStyleSheet("color: #1b7f37; border: none;")
        hb_layout.addWidget(self.health_ok_label)

        self.btn_discover_swcs = QPushButton()
        self.btn_discover_swcs.setStyleSheet(
            "QPushButton { color: #1f5fbf; background: #eef4ff; border: 1px solid #b6d0ff; border-radius: 3px; padding: 2px 8px; }"
        )
        self.btn_discover_swcs.clicked.connect(self._jump_to_discover_swcs)
        hb_layout.addWidget(self.btn_discover_swcs)

        self.btn_fix_ea_errors = QPushButton()
        self.btn_fix_ea_errors.setStyleSheet(
            "QPushButton { color: #b00020; background: #ffebee; border: 1px solid #f5c2c7; border-radius: 3px; padding: 2px 8px; }"
        )
        self.btn_fix_ea_errors.clicked.connect(self._jump_to_ea_issues)
        hb_layout.addWidget(self.btn_fix_ea_errors)

        self.btn_clean_unloaded = QPushButton()
        self.btn_clean_unloaded.setStyleSheet(
            "QPushButton { color: #8a4b00; background: #fff4e5; border: 1px solid #f5d09c; border-radius: 3px; padding: 2px 8px; }"
        )
        self.btn_clean_unloaded.clicked.connect(self._jump_to_unloaded_instances)
        hb_layout.addWidget(self.btn_clean_unloaded)

        self.btn_sync_missing_ea = QPushButton()
        self.btn_sync_missing_ea.setStyleSheet(
            "QPushButton { color: #8a4b00; background: #fff4e5; border: 1px solid #f5d09c; border-radius: 3px; padding: 2px 8px; }"
        )
        self.btn_sync_missing_ea.clicked.connect(self._quick_sync_missing_eas)
        hb_layout.addWidget(self.btn_sync_missing_ea)

        self.btn_assign_unmapped = QPushButton()
        self.btn_assign_unmapped.setStyleSheet(
            "QPushButton { color: #1f5fbf; background: #eef4ff; border: 1px solid #b6d0ff; border-radius: 3px; padding: 2px 8px; }"
        )
        self.btn_assign_unmapped.clicked.connect(self._jump_to_unmapped_events)
        hb_layout.addWidget(self.btn_assign_unmapped)

        self.btn_fix_data_map = QPushButton()
        self.btn_fix_data_map.setStyleSheet(
            "QPushButton { color: #b00020; background: #ffebee; border: 1px solid #f5c2c7; border-radius: 3px; padding: 2px 8px; }"
        )
        self.btn_fix_data_map.clicked.connect(self._jump_to_data_mapping)
        hb_layout.addWidget(self.btn_fix_data_map)

        self.btn_fix_service_map = QPushButton()
        self.btn_fix_service_map.setStyleSheet(
            "QPushButton { color: #8a4b00; background: #fff4e5; border: 1px solid #f5d09c; border-radius: 3px; padding: 2px 8px; }"
        )
        self.btn_fix_service_map.clicked.connect(self._jump_to_service_mapping)
        hb_layout.addWidget(self.btn_fix_service_map)

        hb_layout.addStretch()
        self.btn_goto_generate = QPushButton("前往生成预览 →")
        self.btn_goto_generate.clicked.connect(lambda: self.tabs.setCurrentWidget(self.generate_tab))
        hb_layout.addWidget(self.btn_goto_generate)
        root.addWidget(self.health_bar)

        self.tabs = QTabWidget()
        self.swc_tab = SwcComponentsTab(self.service, self)
        self.bsw_tab = BswBehaviorTab(self.service, self)
        self.task_tab = TaskMappingTab(self.service, self)
        self.assistants_tab = BatchAssistantsTab(self.service, self)
        self.generate_tab = GeneratePreviewTab(self.service, self)

        # Compatibility aliases for child panes & existing tests
        self.modules_tab = self.bsw_tab.instances_tab
        self.ea_tab = self.bsw_tab.ea_tab
        self.data_mapping_tab = self.assistants_tab.data_mapping_tab
        self.service_mapping_tab = self.assistants_tab.service_mapping_tab

        self.tabs.addTab(self.swc_tab, "1. ECU 软件组件 (SWC)")
        self.tabs.addTab(self.bsw_tab, "2. BSW 内核行为 (SchM)")
        self.tabs.addTab(self.task_tab, "3. Task 调度映射")
        self.tabs.addTab(self.assistants_tab, "4. 批量映射与连接助手")
        self.tabs.addTab(self.generate_tab, "5. 生成、输入与诊断")
        self.tabs.currentChanged.connect(self._on_current_tab_changed)
        root.addWidget(self.tabs, 1)

        bottom = QHBoxLayout()
        self.revert_btn = QPushButton("恢复打开前状态")
        self.revert_btn.setEnabled(False)
        self.revert_btn.clicked.connect(self._on_revert)
        bottom.addWidget(self.revert_btn)
        self.help_btn = QPushButton("使用说明 (?)")
        self.help_btn.clicked.connect(self._on_open_help)
        bottom.addWidget(self.help_btn)
        self.live_sync_label = QLabel("🔄 实时同步模式：改动即时生效，支持 Ctrl+Z 撤销")
        self.live_sync_label.hide()
        bottom.addWidget(self.live_sync_label)
        bottom.addStretch()
        self.cancel_btn = QPushButton("取消")
        self.cancel_btn.clicked.connect(self.reject)
        bottom.addWidget(self.cancel_btn)
        self.ok_btn = QPushButton("确定")
        self.ok_btn.setDefault(True)
        self.ok_btn.clicked.connect(self.accept)
        bottom.addWidget(self.ok_btn)
        self.close_btn = self.ok_btn
        root.addLayout(bottom)

        self.swc_tab.config_changed.connect(lambda: self._on_tab_config_changed(self.swc_tab))
        self.bsw_tab.config_changed.connect(lambda: self._on_tab_config_changed(self.bsw_tab))
        self.task_tab.config_changed.connect(lambda: self._on_tab_config_changed(self.task_tab))
        self.assistants_tab.config_changed.connect(lambda: self._on_tab_config_changed(self.assistants_tab))
        self.generate_tab.config_changed.connect(lambda: self._on_tab_config_changed(self.generate_tab))
        self.generate_tab.rescan_inputs_requested.connect(lambda: self.reload_all(rescan_ib=True))
        self.generate_tab.solving_action_requested.connect(self._on_solving_action_requested)
        self.generate_tab.generation_completed.connect(self.generation_completed.emit)
        self.generate_tab.memmap_settings_changed.connect(self.memmap_settings_changed.emit)

        self._update_header_summary()
        self._update_help_button_context()
        if embedded:
            self.set_embedded_mode(True)

    def set_embedded_mode(self, enabled: bool = True) -> None:
        """Toggle IDE live-sync mode (hide OK/Cancel/Revert, push immediate undo commits)."""
        self._embedded = bool(enabled)
        self.ok_btn.setVisible(not self._embedded)
        self.cancel_btn.setVisible(not self._embedded)
        self.revert_btn.setVisible(not self._embedded)
        self.live_sync_label.setVisible(self._embedded)
        if self._embedded:
            self._last_committed_snapshot = self.service.capture_snapshot()

    def sync_after_external_change(self) -> None:
        """Refresh open tabs after external undo/redo/fix without re-emitting live commits."""
        self._reloading_from_external = True
        try:
            self.reload_all(rescan_ib=False)
            self._last_committed_snapshot = self.service.capture_snapshot()
        finally:
            self._reloading_from_external = False

    def _emit_live_commit_if_embedded(self, description: str = "编辑 RTE / SchM 配置") -> None:
        if not self._embedded or self._reloading_from_external:
            return
        after_snap = self.service.capture_snapshot()
        before_snap = self._last_committed_snapshot
        self._last_committed_snapshot = after_snap
        if before_snap is not None and after_snap is not None:
            self.live_edit_committed.emit(before_snap, after_snap, description)

    def current_guide_context(self) -> int:
        """Return active tab index for context-sensitive guide lookup."""
        return self.tabs.currentIndex()

    def _update_help_button_context(self) -> None:
        title = get_guide_title(self.current_guide_context())
        self.help_btn.setToolTip(
            f"查看当前页签「{title}」的针对性原理与参数说明（弹窗内可随时切换至其他页签或完整手册）"
        )

    def select_tab(self, index: int) -> None:
        if 0 <= index < self.tabs.count():
            self.tabs.setCurrentIndex(index)
            self._update_help_button_context()

    def reload_all(self, *, rescan_ib: bool = False) -> None:
        if rescan_ib:
            self.service.reload_ib_index()
            self.service.reload_swc_index()
        self._dirty_tabs.clear()
        self.swc_tab.reload()
        self.bsw_tab.reload()
        self.task_tab.reload()
        self.assistants_tab.reload()
        self.generate_tab.reload()
        self._update_header_summary()

    def _on_current_tab_changed(self, _index: int) -> None:
        cur = self.tabs.currentWidget()
        if cur in self._dirty_tabs:
            self._dirty_tabs.discard(cur)
            if cur is self.generate_tab:
                cur.refresh_preview()
            elif hasattr(cur, "reload"):
                cur.reload()
        self._update_help_button_context()

    def _on_tab_config_changed(self, source: QWidget) -> None:
        self.has_edits = True
        self.revert_btn.setEnabled(True)

        if source is self.swc_tab:
            self._dirty_tabs.add(self.assistants_tab)
            self._dirty_tabs.add(self.task_tab)
            self.generate_tab.refresh_preview()
        elif source is self.bsw_tab:
            if self.tabs.currentWidget() is self.task_tab:
                self.task_tab.reload()
            else:
                self._dirty_tabs.add(self.task_tab)
            self.generate_tab.refresh_preview()
        elif source is self.task_tab:
            self.bsw_tab.reload()
            self._dirty_tabs.add(self.swc_tab)
            self._dirty_tabs.add(self.assistants_tab)
            self._dirty_tabs.add(self.generate_tab)
        elif source is self.assistants_tab:
            self._dirty_tabs.add(self.swc_tab)
            self._dirty_tabs.add(self.generate_tab)
        elif source is self.generate_tab:
            pass

        self._update_header_summary()
        self.config_changed.emit()
        self._emit_live_commit_if_embedded("编辑 RTE / SchM 配置")

    def focus_diagnostic(self, diag: RteSchmDiagnostic) -> None:
        if diag.target_key:
            self.tabs.setCurrentWidget(self.assistants_tab)
            if self.assistants_tab in self._dirty_tabs:
                self._dirty_tabs.discard(self.assistants_tab)
                self.assistants_tab.reload()
            self.assistants_tab.focus_target(diag.target_key)
        elif diag.code == "EA_INVALID_CONFIG":
            self._jump_to_ea_issues()
        elif diag.code in ("DATA_MAPPING_DIRECTION_MISMATCH", "QUEUED_SR_INVALID_LENGTH"):
            self.tabs.setCurrentWidget(self.assistants_tab)
            self.assistants_tab.select_data_mapping()
        else:
            self.select_tab(diag.workbench_tab)

    def _on_solving_action_requested(self, diag: RteSchmDiagnostic) -> None:
        action_id = diag.solving_action_id
        if not action_id:
            return
        if action_id == "goto_tab":
            self.focus_diagnostic(diag)
            return
        if action_id != "rescan_inputs":
            from .auto_fix_confirm_dialog import (
                AutoFixConfirmDialog,
                build_auto_fix_item_from_rte_diagnostic,
            )

            item = build_auto_fix_item_from_rte_diagnostic(diag, service=self.service)
            dialog = AutoFixConfirmDialog([item], batch=False, parent=self)
            if dialog.exec() != QDialog.DialogCode.Accepted:
                return

        mutated, _msg = self.service.apply_solving_action(action_id, diag)
        if mutated:
            self.has_edits = True
            self.revert_btn.setEnabled(True)
        self.reload_all(rescan_ib=False)
        if mutated:
            self.config_changed.emit()
            self._emit_live_commit_if_embedded(diag.solving_action_label or "执行 RTE 问题修复")

    def _on_revert(self) -> None:
        if self.initial_snapshot is not None:
            self.service.restore_snapshot(self.initial_snapshot)
        self.has_edits = False
        self.revert_btn.setEnabled(False)
        self.reload_all(rescan_ib=False)

    def reject(self) -> None:
        if self._embedded:
            super().reject()
            return
        if self.has_edits and self.initial_snapshot is not None:
            self.service.restore_snapshot(self.initial_snapshot)
            self.has_edits = False
        super().reject()

    def _on_open_help(self) -> None:
        RteSchmGuideDialog(self, tab_index=self.current_guide_context()).exec()

    def _jump_to_discover_swcs(self) -> None:
        self.tabs.setCurrentWidget(self.swc_tab)
        if self.swc_tab.discover_btn.isEnabled():
            self.swc_tab.discover_btn.click()

    def _jump_to_ea_issues(self) -> None:
        self.tabs.setCurrentWidget(self.bsw_tab)
        self.ea_tab.module_filter.setCurrentIndex(0)
        self.ea_tab.search_edit.clear()
        self.ea_tab.only_issues_check.setChecked(True)
        if self.ea_tab.table.rowCount() > 0:
            self.ea_tab.table.selectRow(0)
            self.ea_tab.table.scrollToItem(
                self.ea_tab.table.item(0, 0), QAbstractItemView.PositionAtCenter
            )

    def _jump_to_unloaded_instances(self) -> None:
        self.tabs.setCurrentWidget(self.bsw_tab)
        for r_idx, row in enumerate(self.modules_tab._rows):
            if row.status == "unloaded":
                self.modules_tab.table.selectRow(r_idx)
                break

    def _quick_sync_missing_eas(self) -> None:
        self.tabs.setCurrentWidget(self.bsw_tab)
        self.ea_tab._on_sync_missing()

    def _jump_to_unmapped_events(self) -> None:
        self.tabs.setCurrentWidget(self.task_tab)
        self.task_tab.filter_edit.clear()
        if self.task_tab.unmapped_table.rowCount() > 0:
            self.task_tab.unmapped_table.selectRow(0)

    def _jump_to_data_mapping(self) -> None:
        self.tabs.setCurrentWidget(self.assistants_tab)
        if self.assistants_tab in self._dirty_tabs:
            self._dirty_tabs.discard(self.assistants_tab)
            self.assistants_tab.reload()
        self.assistants_tab.select_data_mapping()
        tab = self.data_mapping_tab
        tab.search_edit.clear()
        tab.dir_combo.setCurrentIndex(0)
        idx = tab.status_combo.findData("errors")
        if idx >= 0:
            tab.status_combo.setCurrentIndex(idx)
        tab._apply_filters()
        if tab.table.rowCount() > 0:
            tab.table.selectRow(0)
            tab.table.scrollToItem(tab.table.item(0, 0), QAbstractItemView.PositionAtCenter)
            tab.table.setFocus()

    def _jump_to_service_mapping(self) -> None:
        self.tabs.setCurrentWidget(self.assistants_tab)
        if self.assistants_tab in self._dirty_tabs:
            self._dirty_tabs.discard(self.assistants_tab)
            self.assistants_tab.reload()
        self.assistants_tab.select_service_mapping()
        tab = self.service_mapping_tab
        tab.search_edit.clear()
        tab.only_service_check.setChecked(False)
        tab.only_issues_check.setChecked(True)
        tab._apply_filters()
        if tab.ports_table.rowCount() > 0:
            tab.ports_table.selectRow(0)
            tab.ports_table.scrollToItem(
                tab.ports_table.item(0, 0), QAbstractItemView.PositionAtCenter
            )
            tab.ports_table.setFocus()

    def _update_header_summary(self) -> None:
        proj_name = getattr(self.project, "name", "Project")
        rows = self.modules_tab._rows
        active = sum(1 for r in rows if r.status == "active")
        unloaded = sum(1 for r in rows if r.status == "unloaded")
        ea_rows = self.ea_tab._rows
        ea_err = sum(1 for r in ea_rows if r.validation_error)
        ea_unconf = sum(1 for r in ea_rows if not r.configured)
        unreg_swcs = self.service.discover_unregistered_swc_prototypes()

        if self.task_tab in self._dirty_tabs:
            _, unmapped_rows = self.service.list_task_mappings(include_swc=False)
            unmapped_cnt = len(unmapped_rows)
        else:
            unmapped_cnt = sum(1 for r in self.task_tab._unmapped if not r.is_swc)

        dm_rows = self.service.list_data_mapping_rows() if self.assistants_tab in self._dirty_tabs else self.data_mapping_tab._all_rows
        dm_err = sum(1 for r in dm_rows if r.status in ("broken_com", "direction_mismatch"))
        sp_rows = self.service.list_service_port_rows() if self.assistants_tab in self._dirty_tabs else self.service_mapping_tab._all_ports
        sp_issues = sum(
            1
            for r in sp_rows
            if r.status == "broken" or (r.status == "unconnected" and (r.is_service or r.interface_kind in ("CS", "MODE")))
        )

        self.header_summary_label.setText(
            f"工程：{proj_name}  |  活跃 BSW 实例：{active}  |  未加载：{unloaded}  |  临界区：{len(ea_rows)}（错误 {ea_err}）"
        )

        self.btn_discover_swcs.setText(f"ℹ️ {len(unreg_swcs)} 个未登记 SWC [自动发现]")
        self.btn_discover_swcs.setVisible(bool(unreg_swcs))

        self.btn_fix_ea_errors.setText(f"❌ {ea_err} 个临界区报错 [去修复]")
        self.btn_fix_ea_errors.setVisible(ea_err > 0)

        self.btn_clean_unloaded.setText(f"⚠️ {unloaded} 个未加载实例 [去清理]")
        self.btn_clean_unloaded.setVisible(unloaded > 0)

        self.btn_sync_missing_ea.setText(f"⚠️ {ea_unconf} 个未同步临界区 [一键同步]")
        self.btn_sync_missing_ea.setVisible(ea_unconf > 0)

        self.btn_assign_unmapped.setText(f"ℹ️ {unmapped_cnt} 个未映射事件 [去分配]")
        self.btn_assign_unmapped.setVisible(unmapped_cnt > 0)

        self.btn_fix_data_map.setText(f"❌ {dm_err} 个数据映射冲突 [去绑定]")
        self.btn_fix_data_map.setVisible(dm_err > 0)

        self.btn_fix_service_map.setText(f"⚠️ {sp_issues} 个未连/异常服务端口 [去连接]")
        self.btn_fix_service_map.setVisible(sp_issues > 0)

        all_healthy = (
            ea_err == 0
            and unloaded == 0
            and ea_unconf == 0
            and unmapped_cnt == 0
            and dm_err == 0
            and sp_issues == 0
            and not unreg_swcs
        )
        self.health_ok_label.setVisible(all_healthy)
        self.btn_goto_generate.setVisible(ea_err == 0)
