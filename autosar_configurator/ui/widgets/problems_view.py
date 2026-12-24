from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QTreeWidget,
    QTreeWidgetItem, QLabel, QHeaderView, QToolButton,
    QFrame, QMenu, QPushButton, QSizePolicy
)
from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QIcon, QColor
from typing import List
from ...core.validation_engine import ValidationMessage, ValidationSeverity

class ProblemsView(QWidget):
    """
    Centralized view for displaying all validation errors, warnings, and info messages.
    Features filtering by severity and navigation to source.
    """
    
    item_requested = Signal(str, str)  # container_path, parameter_name
    problem_activated = Signal(object)  # ValidationMessage
    solve_requested = Signal(object)  # ValidationMessage
    solve_all_requested = Signal()
    culprit_requested = Signal(str)  # '<container path>.<parameter>' of the root cause

    _WORKBENCH_RULES = ("RteSchmRule", "CommunicationRule", "SystemServicesRule")
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.messages: List[ValidationMessage] = []
        self._setup_ui()
        
    def _setup_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(2, 2, 2, 2)
        layout.setSpacing(0)
        
        # Toolbar
        toolbar = QFrame()
        toolbar.setObjectName("ProblemsToolbar")
        toolbar_layout = QHBoxLayout(toolbar)
        toolbar_layout.setContentsMargins(5, 2, 5, 2)
        
        self.error_btn = QToolButton()
        self.error_btn.setText("0 Errors")
        self.error_btn.setCheckable(True)
        self.error_btn.setChecked(True)
        self.error_btn.toggled.connect(self._refresh_view)
        
        self.warning_btn = QToolButton()
        self.warning_btn.setText("0 Warnings")
        self.warning_btn.setCheckable(True)
        self.warning_btn.setChecked(True)
        self.warning_btn.toggled.connect(self._refresh_view)
        
        self.info_btn = QToolButton()
        self.info_btn.setText("0 Info")
        self.info_btn.setCheckable(True)
        self.info_btn.setChecked(True)
        self.info_btn.toggled.connect(self._refresh_view)

        toolbar_layout.addWidget(self.error_btn)
        toolbar_layout.addWidget(self.warning_btn)
        toolbar_layout.addWidget(self.info_btn)
        self.solve_feedback = QLabel()
        self.solve_feedback.setTextFormat(Qt.PlainText)
        self.solve_feedback.setSizePolicy(QSizePolicy.Ignored, QSizePolicy.Preferred)
        toolbar_layout.addWidget(self.solve_feedback, 1)

        self.fix_all_btn = QToolButton()
        self.fix_all_btn.setText("⚡ 执行全部可用修复 (0)")
        self.fix_all_btn.setEnabled(False)
        self.fix_all_btn.setToolTip("批量执行当前列表中所有支持自动修复的问题动作，并记入撤销栈")
        self.fix_all_btn.clicked.connect(self.solve_all_requested.emit)
        toolbar_layout.addWidget(self.fix_all_btn)

        layout.addWidget(toolbar)

        # Tree Table
        self.tree = QTreeWidget()
        self.tree.setHeaderLabels(["Description", "Resource", "Path", "Rule", "Action"])
        header = self.tree.header()
        header.setSectionResizeMode(QHeaderView.Interactive)
        header.setStretchLastSection(False)
        header.setMinimumSectionSize(60)
        for col, width in enumerate((420, 160, 260, 140, 190)):
            self.tree.setColumnWidth(col, width)
        self.tree.setAlternatingRowColors(True)
        self.tree.setRootIsDecorated(False)
        self.tree.setContextMenuPolicy(Qt.CustomContextMenu)
        self.tree.customContextMenuRequested.connect(self._show_context_menu)
        self.tree.itemClicked.connect(self._on_item_clicked)
        self.tree.itemDoubleClicked.connect(self._on_item_double_clicked)
        
        layout.addWidget(self.tree)
        
    def set_messages(self, messages: List[ValidationMessage]):
        """Update the list of messages and refresh display"""
        self.messages = messages
        self._update_counts()
        self._refresh_view()
        
    @staticmethod
    def is_automated_solving_message(msg: ValidationMessage) -> bool:
        action_id = getattr(msg, "solving_action_id", None)
        return bool(action_id and action_id not in ("goto_tab", "rescan_inputs"))

    def show_solve_feedback(self, text: str) -> None:
        self.solve_feedback.setText(text)
        self.solve_feedback.setToolTip(text)

    @classmethod
    def format_fixable_summary(cls, messages: List[ValidationMessage]) -> str:
        """Group automated solving messages by action label for tooltips and confirmations."""
        groups: dict[str, int] = {}
        for m in messages:
            if not cls.is_automated_solving_message(m):
                continue
            label = (getattr(m, "solving_action_label", None) or getattr(m, "solving_action_id", "") or "自动修复").strip()
            groups[label] = groups.get(label, 0) + 1
        if not groups:
            return ""
        return "\n".join(f"- {label}：{count} 项" for label, count in groups.items())

    def _update_counts(self):
        errors = sum(1 for m in self.messages if m.severity == ValidationSeverity.ERROR)
        warnings = sum(1 for m in self.messages if m.severity == ValidationSeverity.WARNING)
        infos = sum(1 for m in self.messages if m.severity == ValidationSeverity.INFO)
        fixable_msgs = [m for m in self.messages if self.is_automated_solving_message(m)]
        fixable = len(fixable_msgs)

        self.error_btn.setText(f"{errors} Errors")
        self.warning_btn.setText(f"{warnings} Warnings")
        self.info_btn.setText(f"{infos} Info")
        self.fix_all_btn.setText(f"⚡ 执行全部可用修复 ({fixable})")
        self.fix_all_btn.setEnabled(fixable > 0)
        summary = self.format_fixable_summary(fixable_msgs)
        if summary:
            self.fix_all_btn.setToolTip(
                "将执行以下自动修复动作（可通过撤销回退）：\n" + summary
            )
        else:
            self.fix_all_btn.setToolTip("当前列表中没有可自动修复的问题")
        manual = sum(1 for m in self.messages if getattr(m, "solving_action_id", None) == "goto_tab")
        self.show_solve_feedback(f"{manual} 项需手动处理，点击对应行的 Action 前往配置" if manual else "")
        
    def _refresh_view(self):
        self.tree.clear()
        
        show_errors = self.error_btn.isChecked()
        show_warnings = self.warning_btn.isChecked()
        show_infos = self.info_btn.isChecked()
        
        for msg in self.messages:
            if msg.severity == ValidationSeverity.ERROR and not show_errors:
                continue
            if msg.severity == ValidationSeverity.WARNING and not show_warnings:
                continue
            if msg.severity == ValidationSeverity.INFO and not show_infos:
                continue
                
            severity_str = "Error" if msg.severity == ValidationSeverity.ERROR else \
                          "Warning" if msg.severity == ValidationSeverity.WARNING else "Info"
            
            # Icon/Text color based on severity
            color = QColor("red") if msg.severity == ValidationSeverity.ERROR else \
                    QColor("orange") if msg.severity == ValidationSeverity.WARNING else QColor("blue")
            
            resource = msg.parameter_name if msg.parameter_name else (msg.container_path.split('/')[-1] if msg.container_path else "Module")
            
            culprit = getattr(msg, "culprit_path", None)
            location_text = (
                f"{msg.container_path or ''}  ▶  {culprit}" if culprit else (msg.container_path or "")
            )
            item = QTreeWidgetItem([
                msg.message,
                resource,
                location_text,
                msg.rule_name,
                "",
            ])

            item.setForeground(0, color)
            # 定位列(Resource/Path)使用同色加粗并带浅色底，使出错位置在列表中一眼可辨
            if msg.severity in (ValidationSeverity.ERROR, ValidationSeverity.WARNING):
                location_font = item.font(1)
                location_font.setBold(True)
                tint = QColor(color)
                tint.setAlpha(40)
                for column in (1, 2):
                    item.setForeground(column, color)
                    item.setBackground(column, tint)
                    item.setFont(column, location_font)
            item.setData(0, Qt.UserRole, (msg.container_path, msg.parameter_name))
            item.setData(0, Qt.UserRole + 1, msg)
            if msg.suggested_fix:
                item.setToolTip(0, f"建议：{msg.suggested_fix}")

            self.tree.addTopLevelItem(item)
            action_id = getattr(msg, "solving_action_id", None)
            if action_id:
                is_auto = self.is_automated_solving_message(msg)
                btn_label = getattr(msg, "solving_action_label", None) or ("⚡ 修复" if is_auto else "前往处理")
                btn = QPushButton(btn_label)
                btn.setProperty("solvingButton", True)
                btn.setCursor(Qt.PointingHandCursor)
                prefix = "【将纳入全部自动修复】" if is_auto else "【需手动处理，不会自动执行】"
                tip = f"{prefix}\n{msg.suggested_fix}" if msg.suggested_fix else prefix
                btn.setToolTip(tip)
                btn.clicked.connect(lambda _chk=False, m=msg: self.solve_requested.emit(m))
                self.tree.setItemWidget(item, 4, btn)

    def _show_context_menu(self, pos):
        """Show context menu for rule-specific jump actions."""
        item = self.tree.itemAt(pos)
        if item is None:
            return
        msg = item.data(0, Qt.UserRole + 1)
        rule_name = getattr(msg, "rule_name", None) if msg is not None else None
        action_labels = {
            "RteSchmRule": "⚡ 在 RTE / SchM 工作台对应页签中打开...",
            "CommunicationRule": "📡 在通信配置工作台对应页签中打开...",
            "SystemServicesRule": "🛠️ 在系统服务与诊断工作台对应页签中打开...",
        }
        label = action_labels.get(rule_name)
        has_auto_solve = msg is not None and self.is_automated_solving_message(msg)
        culprit = getattr(msg, "culprit_path", None) if msg is not None else None
        if label or has_auto_solve or culprit:
            menu = QMenu(self)
            if culprit:
                culprit_act = menu.addAction(f"🔴 跳转到问题成因：{culprit}")
                culprit_act.triggered.connect(lambda: self.culprit_requested.emit(culprit))
            if has_auto_solve:
                solve_act = menu.addAction(getattr(msg, "solving_action_label", None) or "⚡ 立即自动修复")
                solve_act.triggered.connect(lambda: self.solve_requested.emit(msg))
            if label:
                act = menu.addAction(label)
                act.triggered.connect(lambda: self.problem_activated.emit(msg))
            menu.exec(self.tree.viewport().mapToGlobal(pos))

    def _activate_item(self, item):
        """Emit navigation signals for a problem row without flickering Basic Editor for workbench rules."""
        if item is None:
            return
        msg = item.data(0, Qt.UserRole + 1)
        rule_name = getattr(msg, "rule_name", None) if msg is not None else None
        if rule_name not in self._WORKBENCH_RULES:
            data = item.data(0, Qt.UserRole)
            if data:
                path, param = data
                self.item_requested.emit(path or "", param or "")
        if msg is not None:
            self.problem_activated.emit(msg)

    def _on_item_clicked(self, item, column):
        """Single-clicking the Description column jumps directly to the problem location."""
        if column == 0:
            self._activate_item(item)

    def _on_item_double_clicked(self, item, column):
        """Handle item double click for navigation"""
        self._activate_item(item)
