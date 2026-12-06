"""9-tab Communication Configuration, DBC/Extract Sync, Gateway, PNC, IpduM/SecOC & Solving Workbench."""

from pathlib import Path
from typing import Any, Optional, Tuple

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
    QComboBox,
    QDialog,
    QDialogButtonBox,
    QHBoxLayout,
    QLabel,
    QMessageBox,
    QPushButton,
    QTabWidget,
    QTextBrowser,
    QVBoxLayout,
    QWidget,
)

from ...core.communication import CommunicationWorkbenchService
from .communication_advanced_tabs import CanNmTab, CommSolvingDialog
from .communication_guide_content import (
    FULL_GUIDE_KEY,
    FULL_GUIDE_TITLE,
    GUIDE_TOPICS,
    get_guide_title,
    get_guide_topic,
    resolve_guide_key,
)
from .communication_p3b_tabs import IpduMSecOcTab
from .communication_tabs import (
    CanMailboxTab,
    ChannelsTab,
    ComSignalGroupTab,
    DbcSyncTab,
    MessagesTab,
    PduRRoutingTab,
    SignalsTab,
)


_FALLBACK_COMM_GUIDE_MD = """# 通信配置工作台使用指南

## 1. 分层原理速览
- **数据通路**：`Com (ComSignal / ComIPdu)` ↔ **`EcuC Pdu (上层)`** ↔ `PduR (RoutingPath)` ↔ **`EcuC Pdu (下层)`** ↔ `CanIf (CAN ID / DLC)` ↔ `Can (硬件控制器/邮箱)` ↔ `CanTrcv`。
- **复用与安全通路**：`Com ↔ PduR ↔ IpduM (Static / Dynamic 复用) ↔ PduR ↔ CanIf`；`Com ↔ PduR ↔ SecOC (MAC / Freshness 鉴权) ↔ PduR ↔ CanIf`。
- **诊断通路**：`Dcm ↔ EcuC ↔ PduR (TRANSPORT_PROTOCOL) ↔ EcuC ↔ CanTp ↔ CanIf ↔ Can`。
- **网络管理与 PNC 通路**：`CanNm (Global / Channel / CanNmPnInfo)` ↔ `ComMChannel / ComMPnc` ↔ `CanSMManagerNetwork` ↔ `CanIfCtrlCfg` ↔ `CanController` ↔ `CanTrcvChannel`。

## 2. 9 个工作台页签概览
1. **Tab 1（总线与通道）**：核对物理通道连通性与波特率（可在 `CanControllerBaudrateConfig` 使用 **`🔢`** 波特率计算器）。
2. **Tab 2（报文与全链路）**：核对 CAN ID / 帧类型 / DLC / 周期，点击 **`一键重排 HandleId`** 消除组内句柄冲突。
3. **Tab 3（信号矩阵与位图）**：在 8×N 网格排查信号重叠与越界。
4. **Tab 4（路由与信号网关）**：子页签 **`PduR PDU 路由`**（IF/TP 与 1 对多组播）与子页签 **`Com 信号网关 (ComGwMapping)`**（RX→1..N TX 信号路由）。
5. **Tab 5（同步派生与增量 Update）**：子页签 **`快速同步派生 (DBC / Extract)`** 预览差异并派生 `EcuC / CanIf / PduR / Com`（支持 `M`/`m<N>` 派生 `IpduM`）；子页签 **`增量 Update 审阅 (3-Way Diff)`** 基于 `comm_matrix_baseline.json` 执行 `Base | Active | New` 三方增量合并，自动保留本地微调并支持下游影响删改审阅与审计报告导出。
6. **Tab 6（Com 信号组 / E2E）**：管理 `ComSignalGroup`、`ComIPduGroup` 及 E2E Profile 绑定。
7. **Tab 7（Can 邮箱与滤波器）**：自动派生 `CanHardwareObject`、`CanHwFilter` 与轮询 `CanMainFunctionRWPeriodRef`。
8. **Tab 8（CanNm 与 PNC 网络管理）**：子页签 **`CanNm 通道与时序`** 配置全局开关、NID/CBV 位置与毫秒级定时器；子页签 **`PNC 局部网络位图`** 编辑 `CanNmPnInfo`、`Byte × Bit` FilterMask 与 `ComMPnc` 簇。
9. **Tab 9（复用与安全 IpduM / SecOC）**：子页签 **`IpduM 多路复用`** 管理静态/动态分段与 8×N 复用位图；子页签 **`SecOC 安全通信`** 管理 DataId/Freshness/MAC/CsmJob 与一键补全 PduR 安全链路。
"""


class CommunicationGuideDialog(QDialog):
    """Built-in context-sensitive documentation dialog for ``CommunicationWorkbench``."""

    def __init__(
        self,
        parent: Optional[QWidget] = None,
        *,
        tab_index: Optional[int] = None,
        sub_tab_index: int = 0,
    ) -> None:
        super().__init__(parent)
        self.resize(940, 740)

        if tab_index is None and parent is not None and hasattr(parent, "current_guide_context"):
            tab_index, sub_tab_index = parent.current_guide_context()

        initial_key = resolve_guide_key(tab_index, sub_tab_index)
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
        self.setWindowTitle(f"通信配置工作台使用说明 — {title}")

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
        guide_path = Path(__file__).resolve().parents[3] / "docs" / "COMMUNICATION_WORKBENCH_GUIDE.md"
        if guide_path.is_file():
            try:
                return guide_path.read_text(encoding="utf-8")
            except OSError:
                pass
        return _FALLBACK_COMM_GUIDE_MD


class CommunicationWorkbench(QDialog):
    """Unified 9-tab workbench for CAN channels, messages, signals, routing/ComGw, sync, signal groups/E2E, Can mailboxes, CanNm/PNC, IpduM/SecOC, and Solving."""

    config_changed = Signal()
    live_edit_committed = Signal(object, object, str)
    navigate_to_path_requested = Signal(str)

    def __init__(self, project: Any, parent: Optional[QWidget] = None, *, embedded: bool = False) -> None:
        super().__init__(parent)
        self.project = project
        self.service = CommunicationWorkbenchService(project)
        self.initial_snapshots = self.service.capture_snapshots()
        self._last_committed_snapshots = self.initial_snapshots
        self._embedded = False
        self._reloading_from_external = False
        self.has_edits = False
        self.pending_navigate_path: Optional[str] = None
        self._dirty_tabs = set()

        proj_name = getattr(project, "name", "Project")
        self.setWindowTitle(f"通信配置工作台 (Communication) — {proj_name}")
        self.resize(1240, 780)

        root = QVBoxLayout(self)

        # Header summary & clickable health-check banner
        header = QVBoxLayout()
        header.setSpacing(4)

        top_row = QHBoxLayout()
        self.header_summary_label = QLabel("")
        self.header_summary_label.setStyleSheet("font-weight: bold; font-size: 13px; color: #1f2328;")
        top_row.addWidget(self.header_summary_label, 1)
        header.addLayout(top_row)

        health_row = QHBoxLayout()
        health_row.setSpacing(6)
        health_title = QLabel("健康检查:")
        health_title.setStyleSheet("color: #555; font-size: 12px;")
        health_row.addWidget(health_title)

        self.health_ok_label = QLabel("✅ 通信链路与信号位域检查通过")
        self.health_ok_label.setStyleSheet(
            "color: #1b7f37; background-color: #e8f5e9; padding: 3px 8px; border-radius: 3px; font-size: 12px;"
        )
        health_row.addWidget(self.health_ok_label)

        self.btn_fix_sig_errors = QPushButton("")
        self.btn_fix_sig_errors.setStyleSheet(
            "color: #b00020; background-color: #ffebee; border: 1px solid #ef9a9a; "
            "padding: 2px 8px; border-radius: 3px; font-weight: bold; font-size: 12px;"
        )
        self.btn_fix_sig_errors.clicked.connect(self._jump_to_signal_errors)
        health_row.addWidget(self.btn_fix_sig_errors)

        self.btn_fix_msg_errors = QPushButton("")
        self.btn_fix_msg_errors.setStyleSheet(
            "color: #b00020; background-color: #ffebee; border: 1px solid #ef9a9a; "
            "padding: 2px 8px; border-radius: 3px; font-weight: bold; font-size: 12px;"
        )
        self.btn_fix_msg_errors.clicked.connect(self._jump_to_message_issues)
        health_row.addWidget(self.btn_fix_msg_errors)

        self.btn_fix_other_errors = QPushButton("")
        self.btn_fix_other_errors.setStyleSheet(
            "color: #b00020; background-color: #ffebee; border: 1px solid #ef9a9a; "
            "padding: 2px 8px; border-radius: 3px; font-weight: bold; font-size: 12px;"
        )
        self.btn_fix_other_errors.clicked.connect(self._jump_to_other_errors)
        health_row.addWidget(self.btn_fix_other_errors)

        self.btn_fix_warnings = QPushButton("")
        self.btn_fix_warnings.setStyleSheet(
            "color: #a65e00; background-color: #fff3e0; border: 1px solid #ffcc80; "
            "padding: 2px 8px; border-radius: 3px; font-size: 12px;"
        )
        self.btn_fix_warnings.clicked.connect(self._jump_to_warnings)
        health_row.addWidget(self.btn_fix_warnings)

        self.btn_solve_issues = QPushButton("")
        self.btn_solve_issues.setStyleSheet(
            "color: #0969da; background-color: #ddf4ff; border: 1px solid #54aeff; "
            "padding: 2px 8px; border-radius: 3px; font-weight: bold; font-size: 12px;"
        )
        self.btn_solve_issues.setToolTip("预览并一键应用可自动修复的通信栈问题")
        self.btn_solve_issues.clicked.connect(self._on_open_solving_dialog)
        health_row.addWidget(self.btn_solve_issues)

        health_row.addStretch()
        header.addLayout(health_row)
        root.addLayout(header)

        # Tabs
        self.tabs = QTabWidget()
        self.channels_tab = ChannelsTab(self.service, self)
        self.messages_tab = MessagesTab(self.service, self)
        self.signals_tab = SignalsTab(self.service, self)
        self.pdur_tab = PduRRoutingTab(self.service, self)
        self.dbc_tab = DbcSyncTab(self.service, self)
        self.signal_group_tab = ComSignalGroupTab(self.service, self)
        self.can_mailbox_tab = CanMailboxTab(self.service, self)
        self.cannm_tab = CanNmTab(self.service, self)
        self.ipdum_secoc_tab = IpduMSecOcTab(self.service, self)

        self.tabs.addTab(self.channels_tab, "1. 总线与通道")
        self.tabs.addTab(self.messages_tab, "2. 报文与全链路")
        self.tabs.addTab(self.signals_tab, "3. 信号矩阵与位图")
        self.tabs.addTab(self.pdur_tab, "4. 路由与信号网关")
        self.tabs.addTab(self.dbc_tab, "5. 同步派生 (DBC/Extract)")
        self.tabs.addTab(self.signal_group_tab, "6. Com 信号组 / E2E")
        self.tabs.addTab(self.can_mailbox_tab, "7. Can 邮箱与滤波器")
        self.tabs.addTab(self.cannm_tab, "8. CanNm 与 PNC 网络管理")
        self.tabs.addTab(self.ipdum_secoc_tab, "9. 复用与安全 (IpduM / SecOC)")
        self.tabs.currentChanged.connect(self._on_current_tab_changed)
        root.addWidget(self.tabs, 1)

        # Footer buttons
        btn_row = QHBoxLayout()
        self.revert_btn = QPushButton("恢复打开前状态")
        self.revert_btn.setEnabled(False)
        self.revert_btn.clicked.connect(self._on_revert)
        btn_row.addWidget(self.revert_btn)

        self.help_btn = QPushButton("使用说明 (?)")
        self.help_btn.setToolTip(
            "打开从 AUTOSAR 通信栈原理到 9 个页签（含 PNC 位图、IpduM 多路复用、SecOC 安全通信与一键修复）的完整使用指南"
        )
        self.help_btn.clicked.connect(self._on_open_guide)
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

        # Signal wiring
        for tab in (
            self.channels_tab,
            self.messages_tab,
            self.signals_tab,
            self.pdur_tab,
            self.signal_group_tab,
            self.can_mailbox_tab,
            self.cannm_tab,
            self.ipdum_secoc_tab,
        ):
            tab.navigate_requested.connect(self._on_navigate_requested)
        for tab in (
            self.messages_tab,
            self.signals_tab,
            self.pdur_tab,
            self.dbc_tab,
            self.signal_group_tab,
            self.can_mailbox_tab,
            self.cannm_tab,
            self.ipdum_secoc_tab,
        ):
            tab.config_changed.connect(lambda src=tab: self._on_tab_config_changed(src))
        self.messages_tab.inspect_signals_requested.connect(self._open_signals_for_ipdu)
        for multi_tab in (
            self.pdur_tab,
            self.dbc_tab,
            self.cannm_tab,
            self.ipdum_secoc_tab,
        ):
            if hasattr(multi_tab, "sub_tabs"):
                multi_tab.sub_tabs.currentChanged.connect(lambda _i: self._update_help_button_context())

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

    def _emit_live_commit_if_embedded(self, description: str = "编辑通信配置") -> None:
        if not self._embedded or self._reloading_from_external:
            return
        after_snaps = self.service.capture_snapshots()
        before_snaps = self._last_committed_snapshots
        self._last_committed_snapshots = after_snaps
        if before_snaps is not None and after_snaps is not None:
            self.live_edit_committed.emit(before_snaps, after_snaps, description)

    def _all_tab_widgets(self):
        return (
            self.channels_tab,
            self.messages_tab,
            self.signals_tab,
            self.pdur_tab,
            self.dbc_tab,
            self.signal_group_tab,
            self.can_mailbox_tab,
            self.cannm_tab,
            self.ipdum_secoc_tab,
        )

    def select_tab(
        self,
        index: int,
        *,
        diagnostic_code: Optional[str] = None,
        module_name: Optional[str] = None,
    ) -> None:
        if 0 <= index < self.tabs.count():
            self.tabs.setCurrentIndex(index)
            code = (diagnostic_code or "").upper()
            mod = (module_name or "").strip().upper()
            if index == 3:
                if code.startswith("COM_GW_"):
                    self.pdur_tab.show_com_gw_subtab()
                else:
                    self.pdur_tab.show_pdur_subtab()
            elif index == 7:
                if code.startswith("CANNM_PNC_"):
                    self.cannm_tab.show_pnc_subtab()
                else:
                    self.cannm_tab.show_channels_subtab()
            elif index == 8:
                if code.startswith("SECOC_") or "SECOC" in code or mod == "SECOC":
                    self.ipdum_secoc_tab.show_secoc_subtab()
                else:
                    self.ipdum_secoc_tab.show_ipdum_subtab()
            self._update_help_button_context()

    def current_guide_context(self) -> Tuple[int, int]:
        """Return active `(tab_index, sub_tab_index)` for context-sensitive guide lookup."""
        tab_idx = self.tabs.currentIndex()
        cur = self.tabs.currentWidget()
        sub_idx = cur.sub_tabs.currentIndex() if (cur is not None and hasattr(cur, "sub_tabs")) else 0
        return tab_idx, sub_idx

    def _update_help_button_context(self) -> None:
        tab_idx, sub_idx = self.current_guide_context()
        title = get_guide_title(tab_idx, sub_idx)
        self.help_btn.setToolTip(
            f"查看当前页签「{title}」的针对性使用说明与排查指南（弹窗内可随时切换至其他页签或完整手册）"
        )

    def reload_all(self) -> None:
        self._dirty_tabs.clear()
        for tab in self._all_tab_widgets():
            tab.reload()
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
        for tab in self._all_tab_widgets():
            if tab is source:
                continue
            if self.tabs.currentWidget() is tab:
                tab.reload()
            else:
                self._dirty_tabs.add(tab)
        self._update_header_summary()
        self.config_changed.emit()
        self._emit_live_commit_if_embedded("编辑通信配置")

    def _on_open_guide(self) -> None:
        tab_idx, sub_idx = self.current_guide_context()
        dlg = CommunicationGuideDialog(self, tab_index=tab_idx, sub_tab_index=sub_idx)
        dlg.exec()

    def _on_open_solving_dialog(self) -> None:
        dlg = CommSolvingDialog(self.service, self)
        if dlg.exec() == QDialog.Accepted and dlg.result is not None and dlg.result.applied_count > 0:
            self.has_edits = True
            self.revert_btn.setEnabled(True)
            self.reload_all()
            self.config_changed.emit()
            self._emit_live_commit_if_embedded("应用通信自动修复")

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

    def _open_signals_for_ipdu(self, ipdu_name: str) -> None:
        if self.signals_tab in self._dirty_tabs:
            self._dirty_tabs.discard(self.signals_tab)
            self.signals_tab.reload()
        self.tabs.setCurrentWidget(self.signals_tab)
        self.signals_tab.focus_ipdu(ipdu_name)

    def _on_navigate_requested(self, path: str) -> None:
        if not path:
            return
        if self.isModal():
            if self.has_edits:
                box = QMessageBox(self)
                box.setIcon(QMessageBox.Question)
                box.setWindowTitle("跳转至基础编辑器")
                box.setText(f"工作台内有未确认的修改，是否在关闭工作台后跳转到：\n{path}")
                btn_commit = box.addButton("提交修改并跳转", QMessageBox.AcceptRole)
                btn_discard = box.addButton("放弃修改并跳转", QMessageBox.DestructiveRole)
                box.addButton("留在工作台", QMessageBox.RejectRole)
                box.exec()
                clicked = box.clickedButton()
                if clicked is btn_commit:
                    self.pending_navigate_path = path
                    self.navigate_to_path_requested.emit(path)
                    self.accept()
                elif clicked is btn_discard:
                    self.pending_navigate_path = path
                    self.navigate_to_path_requested.emit(path)
                    self.reject()
                return
            self.pending_navigate_path = path
            self.navigate_to_path_requested.emit(path)
            self.accept()
            return
        self.pending_navigate_path = path
        self.navigate_to_path_requested.emit(path)

    def _activate_tab_fresh(
        self,
        tab_index: int,
        *,
        diagnostic_code: Optional[str] = None,
        module_name: Optional[str] = None,
    ) -> None:
        if 0 <= tab_index < self.tabs.count():
            widget = self.tabs.widget(tab_index)
            if widget in self._dirty_tabs:
                self._dirty_tabs.discard(widget)
                if hasattr(widget, "reload"):
                    widget.reload()
            self.select_tab(tab_index, diagnostic_code=diagnostic_code, module_name=module_name)

    def _jump_to_signal_errors(self) -> None:
        self._activate_tab_fresh(2)
        self.signals_tab.ipdu_combo.setCurrentIndex(0)
        self.signals_tab.search_edit.clear()
        self.signals_tab.only_issues_check.setChecked(True)

    def _jump_to_message_issues(self) -> None:
        self._activate_tab_fresh(1)
        self.messages_tab.direction_combo.setCurrentIndex(0)
        self.messages_tab.category_combo.setCurrentIndex(0)
        self.messages_tab.search_edit.clear()
        self.messages_tab.only_issues_check.setChecked(True)

    def _jump_to_other_errors(self) -> None:
        diags = [d for d in self.service.collect_diagnostics() if d.severity == "error" and d.workbench_tab not in (1, 2)]
        if not diags:
            return
        first = diags[0]
        self._activate_tab_fresh(
            first.workbench_tab,
            diagnostic_code=first.code,
            module_name=first.module_name,
        )
        if first.workbench_tab == 3:
            if (first.code or "").upper().startswith("COM_GW_"):
                self.pdur_tab.com_gw_widget.search_edit.clear()
            else:
                self.pdur_tab.search_edit.clear()
        elif first.workbench_tab == 6:
            self.can_mailbox_tab.only_issues_check.setChecked(True)
            self.can_mailbox_tab._on_preview()
        elif first.workbench_tab == 7:
            if (first.code or "").upper().startswith("CANNM_PNC_"):
                self.cannm_tab.pnc_widget.search_edit.clear()
            else:
                self.cannm_tab.search_edit.clear()
        elif first.workbench_tab == 8:
            if (
                (first.code or "").upper().startswith("SECOC_")
                or "SECOC" in (first.message or "").upper()
                or (first.module_name or "").upper() == "SECOC"
            ):
                self.ipdum_secoc_tab.secoc_widget.search_edit.clear()
            else:
                self.ipdum_secoc_tab.ipdum_widget.search_edit.clear()

    def _jump_to_warnings(self) -> None:
        diags = [d for d in self.service.collect_diagnostics() if d.severity != "error"]
        if not diags:
            return
        first = diags[0]
        tab = first.workbench_tab
        self._activate_tab_fresh(tab, diagnostic_code=first.code, module_name=first.module_name)
        if tab == 1:
            self.messages_tab.direction_combo.setCurrentIndex(0)
            self.messages_tab.category_combo.setCurrentIndex(0)
            self.messages_tab.search_edit.clear()
            self.messages_tab.only_issues_check.setChecked(True)
        elif tab == 2:
            self.signals_tab.ipdu_combo.setCurrentIndex(0)
            self.signals_tab.search_edit.clear()
            self.signals_tab.only_issues_check.setChecked(True)
        elif tab == 3:
            if (first.code or "").upper().startswith("COM_GW_"):
                self.pdur_tab.com_gw_widget.search_edit.clear()
            else:
                self.pdur_tab.search_edit.clear()
        elif tab == 6:
            self.can_mailbox_tab.only_issues_check.setChecked(True)
            self.can_mailbox_tab._on_preview()
        elif tab == 7:
            if (first.code or "").upper().startswith("CANNM_PNC_"):
                self.cannm_tab.pnc_widget.search_edit.clear()
            else:
                self.cannm_tab.search_edit.clear()
        elif tab == 8:
            if (
                (first.code or "").upper().startswith("SECOC_")
                or "SECOC" in (first.message or "").upper()
                or (first.module_name or "").upper() == "SECOC"
            ):
                self.ipdum_secoc_tab.secoc_widget.search_edit.clear()
            else:
                self.ipdum_secoc_tab.ipdum_widget.search_edit.clear()

    def _update_header_summary(self) -> None:
        proj_name = getattr(self.project, "name", "Project")
        mods = self.service.loaded_comm_modules()
        ch_cnt = len(self.service.list_channel_rows())
        msg_cnt = len(self.service.list_message_rows())
        sig_cnt = len(self.service.list_signal_rows())
        route_cnt = len({r.path_name for r in self.service.list_pdur_routing_rows()})

        diags = self.service.collect_diagnostics()
        sig_errs = sum(1 for d in diags if d.severity == "error" and d.workbench_tab == 2)
        msg_errs = sum(1 for d in diags if d.severity == "error" and d.workbench_tab == 1)
        other_errs = sum(1 for d in diags if d.severity == "error" and d.workbench_tab not in (1, 2))
        warn_cnt = sum(1 for d in diags if d.severity != "error")
        solve_plan = self.service.plan_comm_solving() if diags else None
        solve_cnt = len(solve_plan.actions) if solve_plan else 0

        self.header_summary_label.setText(
            f"工程：{proj_name}  |  已加载模块：{', '.join(mods) or '无'}  |  "
            f"通道：{ch_cnt}  |  报文：{msg_cnt}  |  信号：{sig_cnt}  |  路由：{route_cnt}"
        )

        self.btn_fix_sig_errors.setText(f"❌ {sig_errs} 个信号位域错误 [去调整]")
        self.btn_fix_sig_errors.setVisible(sig_errs > 0)

        self.btn_fix_msg_errors.setText(f"❌ {msg_errs} 个 ID/句柄冲突 [去修复]")
        self.btn_fix_msg_errors.setVisible(msg_errs > 0)

        self.btn_fix_other_errors.setText(f"❌ {other_errs} 个其他配置错误 [去查看]")
        self.btn_fix_other_errors.setVisible(other_errs > 0)

        self.btn_fix_warnings.setText(f"⚠️ {warn_cnt} 个链路/配置告警 [去查看]")
        self.btn_fix_warnings.setVisible(warn_cnt > 0)

        self.btn_solve_issues.setText(f"🔧 一键修复 ({solve_cnt})")
        self.btn_solve_issues.setVisible(solve_cnt > 0)

        self.health_ok_label.setVisible(sig_errs == 0 and msg_errs == 0 and other_errs == 0 and warn_cnt == 0)
