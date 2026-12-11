"""5-tab System Services & Diagnostics Workbench dialog."""

from typing import Any, Optional

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QComboBox,
    QDialog,
    QDialogButtonBox,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTabWidget,
    QTextBrowser,
    QVBoxLayout,
    QWidget,
)

from ...core.services import SystemServicesWorkbenchService
from .system_services_guide_content import (
    FULL_GUIDE_KEY,
    FULL_GUIDE_TITLE,
    GUIDE_TOPICS,
    build_full_guide_markdown,
    get_guide_title,
    get_guide_topic,
    resolve_guide_key,
)
from .system_services_tabs import (
    BswMTab,
    DetCddTab,
    DiagDcmCanTpTab,
    EcuMTab,
    OsResourcesTab,
)


class SystemServicesGuideDialog(QDialog):
    """Built-in context-sensitive documentation dialog for ``SystemServicesWorkbench``."""

    def __init__(self, parent: Optional[QWidget] = None, *, tab_index: Optional[int] = None) -> None:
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
        self.setWindowTitle(f"系统服务工作台使用说明 — {title}")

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
        return build_full_guide_markdown()


class SystemServicesWorkbench(QDialog):
    """Unified 5-tab workbench for EcuM, BswM, Os, Dcm+CanTp, and Det/CDD services."""

    config_changed = Signal()
    live_edit_committed = Signal(object, object, str)
    navigate_to_path_requested = Signal(str)

    def __init__(self, project: Any, parent: Optional[QWidget] = None, *, embedded: bool = False) -> None:
        super().__init__(parent)
        self.project = project
        self.service = SystemServicesWorkbenchService(project)
        self.initial_snapshots = self.service.capture_snapshots()
        self._last_committed_snapshots = self.initial_snapshots
        self._embedded = False
        self._reloading_from_external = False
        self.has_edits = False
        self._dirty_tabs = set()

        proj_name = getattr(project, "name", "Project")
        self.setWindowTitle(f"系统服务与诊断工作台 (System Services & Diagnostics) — {proj_name}")
        self.resize(1240, 800)

        root = QVBoxLayout(self)

        # Header summary & clickable health pills
        header = QVBoxLayout()
        header.setSpacing(4)

        self.header_summary_label = QLabel("")
        self.header_summary_label.setStyleSheet("font-weight: bold; font-size: 13px; color: #1f2328;")
        header.addWidget(self.header_summary_label)

        health_row = QHBoxLayout()
        health_row.setSpacing(6)
        health_title = QLabel("健康检查:")
        health_title.setStyleSheet("color: #555; font-size: 12px;")
        health_row.addWidget(health_title)

        self.health_ok_label = QLabel("✅ 系统服务与诊断链路检查通过")
        self.health_ok_label.setStyleSheet(
            "color: #1b7f37; background-color: #e8f5e9; padding: 3px 8px; border-radius: 3px; font-size: 12px;"
        )
        health_row.addWidget(self.health_ok_label)

        self.btn_fix_ecum = QPushButton("")
        self.btn_fix_bswm = QPushButton("")
        self.btn_fix_os = QPushButton("")
        self.btn_fix_diag = QPushButton("")
        self.btn_fix_det = QPushButton("")
        for tab_idx, btn in (
            (0, self.btn_fix_ecum),
            (1, self.btn_fix_bswm),
            (2, self.btn_fix_os),
            (3, self.btn_fix_diag),
            (4, self.btn_fix_det),
        ):
            btn.setStyleSheet(
                "color: #a65e00; background-color: #fff3e0; border: 1px solid #ffcc80; "
                "padding: 2px 8px; border-radius: 3px; font-size: 12px;"
            )
            btn.clicked.connect(lambda _c=False, idx=tab_idx: self.select_tab(idx))
            health_row.addWidget(btn)

        health_row.addStretch()
        header.addLayout(health_row)
        root.addLayout(header)

        # 5 Tabs
        self.tabs = QTabWidget()
        self.ecum_tab = EcuMTab(self.service, self)
        self.bswm_tab = BswMTab(self.service, self)
        self.os_tab = OsResourcesTab(self.service, self)
        self.diag_tab = DiagDcmCanTpTab(self.service, self)
        self.det_cdd_tab = DetCddTab(self.service, self)

        self.tabs.addTab(self.ecum_tab, "1. EcuM 启动与休眠")
        self.tabs.addTab(self.bswm_tab, "2. BswM 规则与模式")
        self.tabs.addTab(self.os_tab, "3. Os 多核与调度资源")
        self.tabs.addTab(self.diag_tab, "4. Dcm 与 CanTp 诊断")
        self.tabs.addTab(self.det_cdd_tab, "5. Det / CDD 与平台服务")
        self.tabs.currentChanged.connect(self._on_current_tab_changed)
        root.addWidget(self.tabs, 1)

        # Footer
        btn_row = QHBoxLayout()
        self.revert_btn = QPushButton("恢复打开前状态")
        self.revert_btn.setEnabled(False)
        self.revert_btn.clicked.connect(self._on_revert)
        btn_row.addWidget(self.revert_btn)
        self.help_btn = QPushButton("使用说明 (?)")
        self.help_btn.clicked.connect(self._on_open_help)
        btn_row.addWidget(self.help_btn)
        self.live_sync_label = QLabel("🔄 实时同步模式：改动即时生效，支持 Ctrl+Z 撤销")
        self.live_sync_label.hide()
        btn_row.addWidget(self.live_sync_label)
        btn_row.addStretch()

        self.button_box = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        self.button_box.button(QDialogButtonBox.Ok).setText("确定")
        self.button_box.button(QDialogButtonBox.Cancel).setText("取消")
        self.button_box.accepted.connect(self.accept)
        self.button_box.rejected.connect(self.reject)
        btn_row.addWidget(self.button_box)
        root.addLayout(btn_row)

        for tab in (self.ecum_tab, self.bswm_tab, self.os_tab, self.diag_tab, self.det_cdd_tab):
            tab.navigate_requested.connect(self.navigate_to_path_requested.emit)
            tab.config_changed.connect(lambda src=tab: self._on_tab_config_changed(src))

        self._update_header_summary()
        self._update_help_button_context()
        if embedded:
            self.set_embedded_mode(True)

    def set_embedded_mode(self, enabled: bool = True) -> None:
        """Toggle IDE live-sync mode (hide OK/Cancel/Revert, push immediate undo commits)."""
        self._embedded = bool(enabled)
        self.button_box.setVisible(not self._embedded)
        self.revert_btn.setVisible(not self._embedded)
        self.live_sync_label.setVisible(self._embedded)
        if self._embedded:
            self._last_committed_snapshots = self.service.capture_snapshots()

    def sync_after_external_change(self) -> None:
        """Refresh open tabs after external undo/redo/fix without re-emitting live commits."""
        self._reloading_from_external = True
        try:
            self.reload_all()
            self._last_committed_snapshots = self.service.capture_snapshots()
        finally:
            self._reloading_from_external = False

    def _emit_live_commit_if_embedded(self, description: str = "编辑系统服务与诊断配置") -> None:
        if not self._embedded or self._reloading_from_external:
            return
        after_snaps = self.service.capture_snapshots()
        before_snaps = self._last_committed_snapshots
        self._last_committed_snapshots = after_snaps
        if before_snaps is not None and after_snaps is not None:
            self.live_edit_committed.emit(before_snaps, after_snaps, description)

    def current_guide_context(self) -> int:
        """Return active tab index for context-sensitive guide lookup."""
        return self.tabs.currentIndex()

    def _update_help_button_context(self) -> None:
        title = get_guide_title(self.current_guide_context())
        self.help_btn.setToolTip(
            f"查看当前页签「{title}」的针对性原理与参数说明（弹窗内可随时切换至其他页签或完整手册）"
        )

    def _on_open_help(self) -> None:
        SystemServicesGuideDialog(self, tab_index=self.current_guide_context()).exec()

    def select_tab(self, index: int) -> None:
        if 0 <= index < self.tabs.count():
            self.tabs.setCurrentIndex(index)
            self._update_help_button_context()

    def reload_all(self) -> None:
        self._dirty_tabs.clear()
        self.ecum_tab.reload()
        self.bswm_tab.reload()
        self.os_tab.reload()
        self.diag_tab.reload()
        self.det_cdd_tab.reload()
        self._update_header_summary()

    def _on_current_tab_changed(self, _index: int) -> None:
        cur = self.tabs.currentWidget()
        if cur in self._dirty_tabs:
            self._dirty_tabs.discard(cur)
            if hasattr(cur, "reload"):
                cur.reload()
        self._update_help_button_context()

    def _on_tab_config_changed(self, source: QWidget) -> None:
        self.has_edits = True
        self.revert_btn.setEnabled(True)
        for tab in (self.ecum_tab, self.bswm_tab, self.os_tab, self.diag_tab, self.det_cdd_tab):
            if tab is source:
                continue
            if self.tabs.currentWidget() is tab:
                tab.reload()
            else:
                self._dirty_tabs.add(tab)
        self._update_header_summary()
        self.config_changed.emit()
        self._emit_live_commit_if_embedded("编辑系统服务与诊断配置")

    def _on_revert(self) -> None:
        if self.initial_snapshots:
            self.service.restore_snapshots(self.initial_snapshots)
        self.has_edits = False
        self.revert_btn.setEnabled(False)
        self.reload_all()

    def reject(self) -> None:
        if self._embedded:
            super().reject()
            return
        if self.has_edits and self.initial_snapshots:
            self.service.restore_snapshots(self.initial_snapshots)
            self.has_edits = False
        super().reject()

    def _update_header_summary(self) -> None:
        proj_name = getattr(self.project, "name", "Project")
        mods = self.service.loaded_service_modules()
        rules_cnt = len(self.service.list_bswm_rules())
        tasks_cnt = len(self.service.list_os_tasks())
        isrs_cnt = len(self.service.list_os_isrs())
        diag_cnt = len(self.service.list_diag_channels())

        self.header_summary_label.setText(
            f"工程：{proj_name}  |  已加载服务/平台模块：{', '.join(mods[:10]) or '无'}"
            f"{'...' if len(mods) > 10 else ''}  |  "
            f"BswM 规则：{rules_cnt}  |  Os Task/ISR：{tasks_cnt}/{isrs_cnt}  |  诊断通道：{diag_cnt}"
        )

        diags = self.service.collect_diagnostics()
        tab_counts = {0: [0, 0, 0], 1: [0, 0, 0], 2: [0, 0, 0], 3: [0, 0, 0], 4: [0, 0, 0]}
        for d in diags:
            if d.workbench_tab in tab_counts:
                if d.severity == "error":
                    tab_counts[d.workbench_tab][0] += 1
                elif d.severity == "info":
                    tab_counts[d.workbench_tab][2] += 1
                else:
                    tab_counts[d.workbench_tab][1] += 1

        err_style = (
            "color: #b00020; background-color: #ffebee; border: 1px solid #ef9a9a; "
            "padding: 2px 8px; border-radius: 3px; font-weight: bold; font-size: 12px;"
        )
        warn_style = (
            "color: #a65e00; background-color: #fff3e0; border: 1px solid #ffcc80; "
            "padding: 2px 8px; border-radius: 3px; font-size: 12px;"
        )
        info_style = (
            "color: #0b5394; background-color: #e8f4fd; border: 1px solid #90caf9; "
            "padding: 2px 8px; border-radius: 3px; font-size: 12px;"
        )

        total_issues = 0
        for tab_idx, label_prefix, btn in (
            (0, "EcuM", self.btn_fix_ecum),
            (1, "BswM", self.btn_fix_bswm),
            (2, "Os", self.btn_fix_os),
            (3, "Dcm/CanTp", self.btn_fix_diag),
            (4, "Det/CDD", self.btn_fix_det),
        ):
            errs, warns, infos = tab_counts[tab_idx]
            cnt = errs + warns + infos
            total_issues += cnt
            btn.setVisible(cnt > 0)
            if cnt > 0:
                if errs > 0:
                    icon, style = "❌", err_style
                elif warns > 0:
                    icon, style = "⚠️", warn_style
                else:
                    icon, style = "ℹ️", info_style
                btn.setStyleSheet(style)
                btn.setText(f"{icon} {label_prefix}: {cnt} 项 [去查看]")

        self.health_ok_label.setVisible(total_issues == 0)
