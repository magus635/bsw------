"""7-tab Communication Configuration & DBC Derivation Workbench dialog."""

from pathlib import Path
from typing import Any, Optional

from PySide6.QtCore import Signal
from PySide6.QtWidgets import (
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
- **诊断通路**：`Dcm` ↔ `EcuC` ↔ `PduR (TRANSPORT_PROTOCOL)` ↔ `EcuC` ↔ `CanTp` ↔ `CanIf` ↔ `Can`。
- **控制通路**：`ComMChannel` ↔ `CanSMManagerNetwork` ↔ `CanIfCtrlCfg` ↔ `CanController` ↔ `CanTrcvChannel`。

## 2. 推荐 5 步工作流
1. **Tab 1（总线与通道）**：核对物理通道连通性与波特率（可点「在基础编辑器中定位」并在 `CanControllerBaudrateConfig` 使用 **`🔢`** 波特率计算器）。
2. **Tab 5（DBC 同步派生）**：选 `.dbc` 与本机 ECU (`BU_`)，预览差异并派生 `EcuC / CanIf / PduR / Com`。
3. **Tab 2（报文与全链路）**：核对 CAN ID / 帧类型 / DLC / 周期，点击 **`一键重排 HandleId`** 消除组内句柄冲突。
4. **Tab 3（信号矩阵与位图）**：在 8×N 网格排查信号重叠与越界，理解 Motorola (`BIG_ENDIAN`，MSB 起始向低位跨字节) 与 Intel (`LITTLE_ENDIAN`，LSB 起始递增)。
5. **Tab 4（PduR 路由矩阵）**：按需补充或更新路由路径后点击 **`确定`** 写入撤销栈，并在主窗口按 `Ctrl+Shift+S` 保存工程。
"""


class CommunicationGuideDialog(QDialog):
    """Built-in documentation dialog rendering ``docs/COMMUNICATION_WORKBENCH_GUIDE.md``."""

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.setWindowTitle("通信配置工作台与 CAN 波特率使用指南")
        self.resize(920, 720)

        layout = QVBoxLayout(self)
        self.browser = QTextBrowser()
        self.browser.setOpenExternalLinks(True)
        self.browser.setMarkdown(self._load_guide_markdown())
        layout.addWidget(self.browser, 1)

        buttons = QDialogButtonBox(QDialogButtonBox.Close)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)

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
    """Unified 7-tab workbench for CAN channels, messages, signals, PduR routing, DBC sync, Com signal groups / E2E, and Can mailbox derivation."""

    config_changed = Signal()
    navigate_to_path_requested = Signal(str)

    def __init__(self, project: Any, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.project = project
        self.service = CommunicationWorkbenchService(project)
        self.initial_snapshots = self.service.capture_snapshots()
        self.has_edits = False
        self.pending_navigate_path: Optional[str] = None
        self._dirty_tabs = set()

        proj_name = getattr(project, "name", "Project")
        self.setWindowTitle(f"通信配置工作台 (Communication) — {proj_name}")
        self.resize(1200, 780)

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

        self.tabs.addTab(self.channels_tab, "1. 总线与通道")
        self.tabs.addTab(self.messages_tab, "2. 报文与全链路")
        self.tabs.addTab(self.signals_tab, "3. 信号矩阵与位图")
        self.tabs.addTab(self.pdur_tab, "4. PduR 路由矩阵")
        self.tabs.addTab(self.dbc_tab, "5. DBC 同步派生")
        self.tabs.addTab(self.signal_group_tab, "6. Com 信号组 / E2E")
        self.tabs.addTab(self.can_mailbox_tab, "7. Can 邮箱与滤波器")
        self.tabs.currentChanged.connect(self._on_current_tab_changed)
        root.addWidget(self.tabs, 1)

        # Footer buttons
        btn_row = QHBoxLayout()
        self.revert_btn = QPushButton("恢复打开前状态")
        self.revert_btn.setEnabled(False)
        self.revert_btn.clicked.connect(self._on_revert)
        btn_row.addWidget(self.revert_btn)

        self.help_btn = QPushButton("使用说明 (?)")
        self.help_btn.setToolTip("打开从 AUTOSAR 通信栈原理到 7 个页签(含 Com 信号组 / E2E 与 Can 邮箱派生)与波特率计算器的完整使用指南")
        self.help_btn.clicked.connect(self._on_open_guide)
        btn_row.addWidget(self.help_btn)
        btn_row.addStretch()

        button_box = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        button_box.button(QDialogButtonBox.Ok).setText("确定")
        button_box.button(QDialogButtonBox.Cancel).setText("取消")
        button_box.accepted.connect(self.accept)
        button_box.rejected.connect(self.reject)
        btn_row.addWidget(button_box)
        root.addLayout(btn_row)

        # Signal wiring
        for tab in (self.channels_tab, self.messages_tab, self.signals_tab, self.pdur_tab, self.signal_group_tab, self.can_mailbox_tab):
            tab.navigate_requested.connect(self._on_navigate_requested)
        for tab in (self.messages_tab, self.signals_tab, self.pdur_tab, self.dbc_tab, self.signal_group_tab, self.can_mailbox_tab):
            tab.config_changed.connect(lambda src=tab: self._on_tab_config_changed(src))
        self.messages_tab.inspect_signals_requested.connect(self._open_signals_for_ipdu)

        self._update_header_summary()

    def select_tab(self, index: int) -> None:
        if 0 <= index < self.tabs.count():
            self.tabs.setCurrentIndex(index)

    def reload_all(self) -> None:
        self._dirty_tabs.clear()
        self.channels_tab.reload()
        self.messages_tab.reload()
        self.signals_tab.reload()
        self.pdur_tab.reload()
        self.dbc_tab.reload()
        self.signal_group_tab.reload()
        self.can_mailbox_tab.reload()
        self._update_header_summary()

    def _on_current_tab_changed(self, _index: int) -> None:
        cur = self.tabs.currentWidget()
        if cur in self._dirty_tabs:
            self._dirty_tabs.discard(cur)
            if hasattr(cur, "reload"):
                cur.reload()

    def _on_tab_config_changed(self, source: QWidget) -> None:
        self.has_edits = True
        self.revert_btn.setEnabled(True)
        all_tabs = (self.channels_tab, self.messages_tab, self.signals_tab, self.pdur_tab, self.dbc_tab, self.signal_group_tab, self.can_mailbox_tab)
        for tab in all_tabs:
            if tab is source:
                continue
            if self.tabs.currentWidget() is tab:
                tab.reload()
            else:
                self._dirty_tabs.add(tab)
        self._update_header_summary()
        self.config_changed.emit()

    def _on_open_guide(self) -> None:
        dlg = CommunicationGuideDialog(self)
        dlg.exec()

    def _on_revert(self) -> None:
        if self.initial_snapshots:
            self.service.restore_snapshots(self.initial_snapshots)
        self.has_edits = False
        self.revert_btn.setEnabled(False)
        self.reload_all()

    def reject(self) -> None:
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

    def _activate_tab_fresh(self, tab_index: int) -> None:
        if 0 <= tab_index < self.tabs.count():
            widget = self.tabs.widget(tab_index)
            if widget in self._dirty_tabs:
                self._dirty_tabs.discard(widget)
                if hasattr(widget, "reload"):
                    widget.reload()
            self.select_tab(tab_index)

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
        tab = diags[0].workbench_tab
        self._activate_tab_fresh(tab)
        if tab == 3:
            self.pdur_tab.search_edit.clear()

    def _jump_to_warnings(self) -> None:
        diags = [d for d in self.service.collect_diagnostics() if d.severity != "error"]
        if not diags:
            return
        tab = diags[0].workbench_tab
        self._activate_tab_fresh(tab)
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
            self.pdur_tab.search_edit.clear()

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

        self.btn_fix_warnings.setText(f"⚠️ {warn_cnt} 个链路/长度告警 [去查看]")
        self.btn_fix_warnings.setVisible(warn_cnt > 0)

        self.health_ok_label.setVisible(sig_errs == 0 and msg_errs == 0 and other_errs == 0 and warn_cnt == 0)
