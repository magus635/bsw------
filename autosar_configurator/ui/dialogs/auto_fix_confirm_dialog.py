"""Unified confirmation & detail-preview dialog for single and batch auto-fixes.

Every mutating Solving Action (from ProblemsView, ProjectUpdateDialog, or the
RTE/SchM Workbench) passes through :class:`AutoFixConfirmDialog` so the user
reviews:

1. **Where** the problem is (module, path, diagnostic code / rule)
2. **Why** it happened (problem cause)
3. **What** will be changed (concrete repair plan)
4. **Risks / reversibility** (Pre-lock handling, cross-module impact, Undo)

In batch mode the user can inspect each item individually or view a combined
report of all selected items, and selectively check/uncheck items before
applying.
"""
from dataclasses import dataclass
from typing import Any, List, Optional, Sequence, Tuple

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor
from PySide6.QtWidgets import (
    QDialog,
    QFrame,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QPlainTextEdit,
    QPushButton,
    QSplitter,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

__all__ = [
    "AutoFixItem",
    "AutoFixConfirmDialog",
    "build_auto_fix_item_from_message",
    "build_auto_fix_item_from_rte_diagnostic",
]

_SEVERITY_LABELS = {
    "error": "ERROR",
    "warning": "WARNING",
    "info": "INFO",
}

_SEVERITY_COLORS = {
    "error": QColor("#d93025"),
    "warning": QColor("#d97706"),
    "info": QColor("#1a73e8"),
}

# Structured plan & impact metadata for RTE/SchM solving actions so single and
# batch previews always explain concrete mutations clearly.
_RTE_ACTION_PLANS: dict[str, Tuple[str, str, str]] = {
    # action_id: (affected_modules, plan_summary, risk_note)
    "clean_unloaded_bsw": (
        "Rte",
        "从 Rte 配置中移除工程未加载 BSW 模块对应的 RteBswModuleInstance 容器及其孤立引用，避免生成无效的 SchM 代码。",
        "仅修改 Rte 内存配置并记入撤销栈（Ctrl+Z 可回退）；不影响工程中的其他模块文件。",
    ),
    "sync_missing_ea": (
        "Rte",
        "按 BSW InternalBehavior 声明在 Rte 对应 RteBswModuleInstance 下自动补齐缺失的 RteBswExclusiveAreaImpl 容器，并写入默认临界区保护配置。",
        "受 Pre-Compile 锁保护的条目将被自动跳过；执行后可通过 Ctrl+Z 撤销。",
    ),
    "discover_swc_instances": (
        "Rte",
        "根据已扫描的 Composition / SWC ARXML 原型，在 Rte 中自动创建缺失的 RteSwComponentInstance 容器并关联对应 SWC 类型引用。",
        "仅补充缺失实例，不覆盖已有 SWC 实例配置；执行后可通过 Ctrl+Z 撤销。",
    ),
    "auto_match_data_mapping": (
        "Rte",
        "按端口数据元素名称与方向，在当前 ComSignal 列表中执行唯一匹配，并自动写入对应的 RteDataMapping 映射。",
        "仅在存在唯一候选 ComSignal 时自动写入，多候选或无匹配项将保持不变；可通过 Ctrl+Z 撤销。",
    ),
    "auto_connect_services": (
        "Rte",
        "按接口与端口兼容性执行唯一匹配，自动将需求端口（R-Port）连接到对应的服务/提供方端口（P-Port）。",
        "仅在存在唯一兼容提供方时自动连接，多候选或无匹配项将保持不变；可通过 Ctrl+Z 撤销。",
    ),
    "sync_ioc_to_os": (
        "Rte, Os",
        "依据 Rte 跨核/跨分区通信需求，在 Os 模块中自动创建或同步对应的 OsIocCommunication 通道及收发端容器。",
        "会同时影响 Os 配置并记入撤销栈（Ctrl+Z 可整体回退），建议执行后核对跨核发送/接收应用映射。",
    ),
    "sync_com_sg_array_api": (
        "Rte, Com",
        "在 Com 模块中为涉及的 ComSignalGroup 开启数组访问 API 开关（ComEnableSignalGroupArrayApi = true），与 RTE 访问方式保持一致。",
        "会同时修改 Com 模块配置并记入撤销栈（Ctrl+Z 可整体回退）。",
    ),
}


@dataclass
class AutoFixItem:
    """One reviewable automatic repair entry presented to the user before execution."""

    item_id: str
    title: str
    severity: str  # "error" | "warning" | "info"
    code: str
    module_name: str
    location: str
    cause: str
    plan: str
    risk_note: str = ""
    checked: bool = True
    payload: Any = None


def _norm_severity(value: Any) -> str:
    if value is None:
        return "warning"
    raw = getattr(value, "value", value)
    text = str(raw).strip().lower()
    if text in _SEVERITY_LABELS:
        return text
    if "err" in text:
        return "error"
    if "info" in text:
        return "info"
    return "warning"


def _parse_details_kv(details: Optional[str]) -> dict[str, str]:
    parsed: dict[str, str] = {}
    if not details:
        return parsed
    for part in str(details).split(";"):
        if "=" in part:
            k, v = part.split("=", 1)
            parsed[k.strip()] = v.strip()
    return parsed


def _strip_leading_bolt(text: str) -> str:
    cleaned = text.strip()
    if cleaned.startswith("⚡"):
        cleaned = cleaned[1:].strip()
    return cleaned


def _combine_plan_lines(*parts: Optional[str]) -> str:
    seen: List[str] = []
    for p in parts:
        text = (p or "").strip()
        if not text:
            continue
        if any(text == prev or text in prev for prev in seen):
            continue
        seen.append(text)
    return "\n".join(seen)


def build_auto_fix_item_from_rte_diagnostic(
    diag: Any,
    index: int = 0,
    *,
    service: Any = None,
) -> AutoFixItem:
    """Build an :class:`AutoFixItem` from an ``RteSchmDiagnostic``.

    When ``service`` (an :class:`RteWorkbenchService`) is provided, a read-only
    dry-run preview is queried so the user sees the exact concrete objects that
    will be created, updated, or removed.
    """
    action_id = (getattr(diag, "solving_action_id", None) or "").strip()
    title = _strip_leading_bolt(
        getattr(diag, "solving_action_label", None) or action_id or "自动修复"
    )
    code = (getattr(diag, "code", None) or action_id or "RTE").strip()
    container_path = (getattr(diag, "container_path", None) or "").strip()
    param_name = (getattr(diag, "parameter_name", None) or "").strip()
    location = f"{container_path}.{param_name}" if (container_path and param_name) else (container_path or param_name or "Rte")

    modules, base_plan, risk = _RTE_ACTION_PLANS.get(
        action_id,
        (
            "Rte",
            "执行该项对应的 RTE/SchM 自动修复逻辑并同步相关配置。",
            "执行后可通过 Ctrl+Z 撤销。",
        ),
    )
    target_key = getattr(diag, "target_key", None)
    target_line = ""
    if target_key:
        target_line = f"作用目标：{' / '.join(str(x) for x in target_key)}"

    preview_block = ""
    if service is not None and action_id and hasattr(service, "preview_solving_action"):
        try:
            preview_lines = service.preview_solving_action(action_id, diag)
        except Exception:
            preview_lines = []
        if preview_lines:
            preview_block = "预期具体变更：\n" + "\n".join(preview_lines)

    suggested = (getattr(diag, "suggested_fix", None) or "").strip()
    plan = _combine_plan_lines(
        base_plan,
        preview_block,
        target_line,
        f"补充说明：{suggested}" if suggested else "",
    )
    cause = (getattr(diag, "message", None) or "").strip() or f"触发诊断规则 {code}"

    return AutoFixItem(
        item_id=f"rte:{action_id}:{index}",
        title=title,
        severity=_norm_severity(getattr(diag, "severity", None)),
        code=code,
        module_name=modules,
        location=location,
        cause=cause,
        plan=plan,
        risk_note=risk,
        checked=True,
        payload=diag,
    )


def build_auto_fix_item_from_message(
    msg: Any,
    index: int = 0,
    *,
    rte_service: Any = None,
) -> AutoFixItem:
    """Build an :class:`AutoFixItem` from a ``ValidationMessage``."""
    action_id = (getattr(msg, "solving_action_id", None) or "").strip()
    payload = getattr(msg, "solving_payload", None)
    details_kv = _parse_details_kv(getattr(msg, "details", None))

    # Communication solving action payload (CommSolvingAction)
    if action_id.startswith("comm:") or getattr(msg, "rule_name", None) == "CommunicationRule":
        title = _strip_leading_bolt(
            getattr(payload, "title", None)
            or getattr(msg, "solving_action_label", None)
            or action_id
            or "通信配置自动修复"
        )
        code = (
            getattr(payload, "code", None)
            or details_kv.get("code")
            or getattr(msg, "rule_name", None)
            or "CommunicationRule"
        )
        module_name = (
            getattr(payload, "module_name", None)
            or details_kv.get("module")
            or "Communication"
        )
        cpath = (
            getattr(payload, "container_path", None)
            or getattr(msg, "container_path", None)
            or ""
        ).strip()
        pname = (getattr(msg, "parameter_name", None) or "").strip()
        location = f"{cpath}.{pname}" if (cpath and pname) else (cpath or pname or module_name)

        cause = (getattr(msg, "message", None) or "").strip() or f"检测到通信栈一致性问题（{code}）"
        action_desc = (getattr(payload, "description", None) or "").strip()
        suggested = (getattr(msg, "suggested_fix", None) or "").strip()
        plan = _combine_plan_lines(
            f"具体变更：{action_desc}" if action_desc else "",
            f"修复建议：{suggested}" if suggested else "",
        ) or f"执行通信栈修复动作「{title}」。"
        risk = "会直接更新对应通信模块配置并记入撤销栈（Ctrl+Z 可回退）；若目标参数受 Pre-Compile 锁保护将被自动跳过。"

        return AutoFixItem(
            item_id=f"{action_id}:{index}",
            title=title,
            severity=_norm_severity(getattr(msg, "severity", None)),
            code=str(code),
            module_name=str(module_name),
            location=location,
            cause=cause,
            plan=plan,
            risk_note=risk,
            checked=True,
            payload=msg,
        )

    # RTE/SchM diagnostic payload or generic ValidationMessage
    if action_id in _RTE_ACTION_PLANS or getattr(msg, "rule_name", None) == "RteSchmRule":
        diag_like = payload if payload is not None else msg
        item = build_auto_fix_item_from_rte_diagnostic(diag_like, index=index, service=rte_service)
        # Preserve original ValidationMessage as payload so controller dispatches cleanly
        if getattr(msg, "message", None):
            item.cause = str(msg.message).strip()
        if getattr(msg, "container_path", None) and not item.location:
            item.location = str(msg.container_path).strip()
        item.severity = _norm_severity(getattr(msg, "severity", None))
        item.payload = msg
        return item

    # Generic fallback for any future automated solving rule
    title = _strip_leading_bolt(
        getattr(msg, "solving_action_label", None) or action_id or "自动修复"
    )
    code = details_kv.get("code") or getattr(msg, "rule_name", None) or "Validation"
    cpath = (getattr(msg, "container_path", None) or "").strip()
    pname = (getattr(msg, "parameter_name", None) or "").strip()
    location = f"{cpath}.{pname}" if (cpath and pname) else (cpath or pname or "Project")
    module_name = details_kv.get("module") or (cpath.strip("/").split("/", 1)[0] if cpath else "Project")
    cause = (getattr(msg, "message", None) or "").strip() or f"触发校验规则 {code}"
    suggested = (getattr(msg, "suggested_fix", None) or "").strip()
    plan = suggested or f"执行自动修复动作「{title}」。"
    return AutoFixItem(
        item_id=f"{action_id or 'fix'}:{index}",
        title=title,
        severity=_norm_severity(getattr(msg, "severity", None)),
        code=str(code),
        module_name=str(module_name),
        location=location,
        cause=cause,
        plan=plan,
        risk_note="执行后可通过 Ctrl+Z 撤销。",
        checked=True,
        payload=msg,
    )


class AutoFixConfirmDialog(QDialog):
    """Structured review & confirmation dialog for single or batch automatic fixes."""

    def __init__(
        self,
        items: Sequence[AutoFixItem],
        *,
        batch: Optional[bool] = None,
        parent: Optional[QWidget] = None,
    ) -> None:
        super().__init__(parent)
        self._items: List[AutoFixItem] = list(items)
        self._is_batch: bool = bool(batch) if batch is not None else len(self._items) > 1
        self._showing_all_details: bool = False

        self.setWindowTitle("批量自动修复确认" if self._is_batch else "确认自动修复")
        self.resize(960, 620) if self._is_batch else self.resize(680, 440)
        self._setup_ui()

    # ------------------------------------------------------------------
    # Public API
    # ------------------------------------------------------------------

    @property
    def items(self) -> List[AutoFixItem]:
        return list(self._items)

    def selected_items(self) -> List[AutoFixItem]:
        """Return the items approved by the user (all items in single mode, checked in batch)."""
        if not self._is_batch:
            return list(self._items)
        chosen: List[AutoFixItem] = []
        for row in range(self.table.rowCount()):
            chk = self.table.item(row, 0)
            if chk is not None and chk.checkState() == Qt.Checked:
                chosen.append(self._items[row])
        return chosen

    def format_item_detail(self, item: AutoFixItem, *, index: Optional[int] = None) -> str:
        prefix = f"#{index} " if index is not None else ""
        sev = _SEVERITY_LABELS.get(item.severity, item.severity.upper())
        lines = [
            f"{prefix}{item.title}  [{sev} | {item.code}]",
            f"受影响模块：{item.module_name}",
            f"定位路径：{item.location}",
            "",
            "【问题发生原因】",
            item.cause,
            "",
            "【修复方案与预期变更】",
            item.plan,
        ]
        if item.risk_note:
            lines.extend([
                "",
                "【风险与注意事项】",
                item.risk_note,
            ])
        return "\n".join(lines)

    def format_all_selected_details(self) -> str:
        selected = self.selected_items()
        if not selected:
            return "当前未勾选任何修复项。"
        blocks = [
            self.format_item_detail(item, index=i + 1)
            for i, item in enumerate(selected)
        ]
        return ("\n\n" + ("─" * 60) + "\n\n").join(blocks)

    # ------------------------------------------------------------------
    # UI construction
    # ------------------------------------------------------------------

    def _setup_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setSpacing(10)

        self.summary_label = QLabel("")
        self.summary_label.setWordWrap(True)
        layout.addWidget(self.summary_label)

        if self._is_batch:
            self._setup_batch_body(layout)
        else:
            self._setup_single_body(layout)

        # Bottom action buttons
        btn_row = QHBoxLayout()
        btn_row.addStretch()
        self.cancel_btn = QPushButton("取消")
        self.cancel_btn.clicked.connect(self.reject)
        btn_row.addWidget(self.cancel_btn)

        self.confirm_btn = QPushButton("确认执行修复")
        self.confirm_btn.setDefault(True)
        self.confirm_btn.clicked.connect(self.accept)
        btn_row.addWidget(self.confirm_btn)
        layout.addLayout(btn_row)

        self._refresh_summary_and_buttons()

    def _setup_single_body(self, layout: QVBoxLayout) -> None:
        self.table = None
        self.detail_view = QPlainTextEdit()
        self.detail_view.setReadOnly(True)
        if self._items:
            self.detail_view.setPlainText(self.format_item_detail(self._items[0]))
        layout.addWidget(self.detail_view, 1)

    def _setup_batch_body(self, layout: QVBoxLayout) -> None:
        # Selection toolbar
        sel_row = QHBoxLayout()
        self.select_all_btn = QPushButton("全选")
        self.select_all_btn.clicked.connect(lambda: self._set_all_checked(True))
        sel_row.addWidget(self.select_all_btn)

        self.deselect_all_btn = QPushButton("全不选")
        self.deselect_all_btn.clicked.connect(lambda: self._set_all_checked(False))
        sel_row.addWidget(self.deselect_all_btn)

        if any(i.severity == "error" for i in self._items) and any(
            i.severity != "error" for i in self._items
        ):
            self.errors_only_btn = QPushButton("仅选错误 (ERROR)")
            self.errors_only_btn.clicked.connect(self._select_errors_only)
            sel_row.addWidget(self.errors_only_btn)
        else:
            self.errors_only_btn = None

        sel_row.addStretch()

        self.toggle_all_details_btn = QPushButton("查看全部已勾选明细")
        self.toggle_all_details_btn.setCheckable(True)
        self.toggle_all_details_btn.toggled.connect(self._on_toggle_all_details)
        sel_row.addWidget(self.toggle_all_details_btn)
        layout.addLayout(sel_row)

        splitter = QSplitter(Qt.Vertical)

        self.table = QTableWidget(len(self._items), 6)
        self.table.setHorizontalHeaderLabels([
            "执行",
            "级别",
            "模块",
            "定位路径",
            "修复动作",
            "问题原因 / 方案摘要",
        ])
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setSelectionMode(QTableWidget.SingleSelection)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        self.table.setAlternatingRowColors(True)
        self.table.verticalHeader().setVisible(False)
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.Interactive)
        header.setSectionResizeMode(4, QHeaderView.Interactive)
        header.setSectionResizeMode(5, QHeaderView.Stretch)
        self.table.setColumnWidth(3, 210)
        self.table.setColumnWidth(4, 180)

        for row, item in enumerate(self._items):
            chk = QTableWidgetItem("")
            chk.setFlags(Qt.ItemIsEnabled | Qt.ItemIsSelectable | Qt.ItemIsUserCheckable)
            chk.setCheckState(Qt.Checked if item.checked else Qt.Unchecked)
            self.table.setItem(row, 0, chk)

            sev_label = _SEVERITY_LABELS.get(item.severity, item.severity.upper())
            sev_item = QTableWidgetItem(sev_label)
            sev_color = _SEVERITY_COLORS.get(item.severity)
            if sev_color is not None:
                sev_item.setForeground(sev_color)
            font = sev_item.font()
            font.setBold(True)
            sev_item.setFont(font)
            self.table.setItem(row, 1, sev_item)

            self.table.setItem(row, 2, QTableWidgetItem(item.module_name))
            self.table.setItem(row, 3, QTableWidgetItem(item.location))
            self.table.setItem(row, 4, QTableWidgetItem(item.title))

            brief = f"原因：{item.cause} ｜ 方案：{item.plan.splitlines()[0]}"
            brief_item = QTableWidgetItem(brief)
            brief_item.setToolTip(self.format_item_detail(item, index=row + 1))
            self.table.setItem(row, 5, brief_item)

        self.table.itemChanged.connect(self._on_table_item_changed)
        self.table.currentCellChanged.connect(self._on_current_row_changed)
        splitter.addWidget(self.table)

        detail_frame = QFrame()
        detail_layout = QVBoxLayout(detail_frame)
        detail_layout.setContentsMargins(0, 4, 0, 0)
        self.detail_header = QLabel("选中项详细说明（原因、修复方案与风险）：")
        detail_layout.addWidget(self.detail_header)

        self.detail_view = QPlainTextEdit()
        self.detail_view.setReadOnly(True)
        detail_layout.addWidget(self.detail_view, 1)
        splitter.addWidget(detail_frame)

        splitter.setSizes([280, 260])
        layout.addWidget(splitter, 1)

        if self._items:
            self.table.selectRow(0)
            self._show_row_detail(0)

    # ------------------------------------------------------------------
    # Slots & refresh helpers
    # ------------------------------------------------------------------

    def _set_all_checked(self, checked: bool) -> None:
        if self.table is None:
            return
        state = Qt.Checked if checked else Qt.Unchecked
        self.table.blockSignals(True)
        try:
            for row in range(self.table.rowCount()):
                chk = self.table.item(row, 0)
                if chk is not None:
                    chk.setCheckState(state)
        finally:
            self.table.blockSignals(False)
        self._refresh_summary_and_buttons()
        if self._showing_all_details:
            self.detail_view.setPlainText(self.format_all_selected_details())

    def _select_errors_only(self) -> None:
        if self.table is None:
            return
        self.table.blockSignals(True)
        try:
            for row, item in enumerate(self._items):
                chk = self.table.item(row, 0)
                if chk is not None:
                    chk.setCheckState(Qt.Checked if item.severity == "error" else Qt.Unchecked)
        finally:
            self.table.blockSignals(False)
        self._refresh_summary_and_buttons()
        if self._showing_all_details:
            self.detail_view.setPlainText(self.format_all_selected_details())

    def _on_table_item_changed(self, item: QTableWidgetItem) -> None:
        if item.column() != 0:
            return
        self._refresh_summary_and_buttons()
        if self._showing_all_details:
            self.detail_view.setPlainText(self.format_all_selected_details())

    def _on_current_row_changed(self, current_row: int, _cur_col: int, _prev_row: int, _prev_col: int) -> None:
        if not self._showing_all_details:
            self._show_row_detail(current_row)

    def _on_toggle_all_details(self, checked: bool) -> None:
        self._showing_all_details = bool(checked)
        if self._showing_all_details:
            self.detail_header.setText("全部已勾选修复项完整说明：")
            self.detail_view.setPlainText(self.format_all_selected_details())
        else:
            self.detail_header.setText("选中项详细说明（原因、修复方案与风险）：")
            row = self.table.currentRow() if self.table is not None else 0
            self._show_row_detail(row if row >= 0 else 0)

    def _show_row_detail(self, row: int) -> None:
        if 0 <= row < len(self._items):
            self.detail_view.setPlainText(self.format_item_detail(self._items[row], index=row + 1))
        else:
            self.detail_view.setPlainText("")

    def _refresh_summary_and_buttons(self) -> None:
        selected = self.selected_items()
        modules = sorted({
            m.strip()
            for it in selected
            for m in it.module_name.split(",")
            if m.strip()
        })
        mod_text = "、".join(modules) if modules else "无"
        if self._is_batch:
            self.summary_label.setText(
                f"共检测到 {len(self._items)} 项可自动修复问题，当前已勾选 {len(selected)} 项"
                f"（涉及模块：{mod_text}）。请逐条核对原因与修复方案后再确认执行；"
                "未勾选项与需手动处理项不会被修改，执行后支持 Ctrl+Z 撤销。"
            )
            self.confirm_btn.setText(f"确认执行已勾选修复 ({len(selected)})")
            self.confirm_btn.setEnabled(len(selected) > 0)
        else:
            self.summary_label.setText(
                f"请确认以下自动修复的问题原因与修复方案（涉及模块：{mod_text}），确认后再执行修改。"
            )
            self.confirm_btn.setText("确认执行修复")
            self.confirm_btn.setEnabled(len(selected) > 0)
