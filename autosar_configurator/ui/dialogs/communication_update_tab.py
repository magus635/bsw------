"""Tab 5 sub-tab: System Extract / DBC Incremental 3-Way Update Workflow UI."""

from pathlib import Path
from typing import Dict, List, Optional

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QBrush, QColor, QFont
from PySide6.QtWidgets import (
    QAbstractItemView,
    QCheckBox,
    QComboBox,
    QDialog,
    QDialogButtonBox,
    QFileDialog,
    QGroupBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QRadioButton,
    QSplitter,
    QTableWidget,
    QTableWidgetItem,
    QTextBrowser,
    QVBoxLayout,
    QWidget,
)

from ...core.communication import (
    CommUpdateItem,
    CommUpdatePlan,
    CommUpdateResult,
    CommunicationWorkbenchService,
)
from ...core.communication.update_workflow import _format_val
from ...core.importers.dbc_importer import DbcParser

_OK_COLOR = QColor("#1b7f37")
_INFO_COLOR = QColor("#0969da")
_WARN_COLOR = QColor("#a65e00")
_ERROR_COLOR = QColor("#b00020")
_MUTED_COLOR = QColor("#57606a")

_CHANGE_BADGES = {
    "add": ("➕ 新增", _OK_COLOR),
    "update": ("🔄 快进更新", _INFO_COLOR),
    "local_preserved": ("🛡️ 本地保留", _OK_COLOR),
    "conflict": ("⚠️ 三方冲突", _ERROR_COLOR),
    "delete": ("🗑️ 拟删除", _WARN_COLOR),
    "delete_conflict": ("🚨 受影响删除", _ERROR_COLOR),
    "local_only": ("📌 仅本地", _MUTED_COLOR),
    "unchanged": ("· 未变化", _MUTED_COLOR),
}

_FIELD_KIND_BADGES = {
    "fast_forward": ("上游快进", _INFO_COLOR),
    "local_preserved": ("保留本地修改", _OK_COLOR),
    "conflict": ("三方冲突", _ERROR_COLOR),
    "unchanged": ("一致", _MUTED_COLOR),
}

_RES_LABELS = {
    "accept_new": "采用新矩阵",
    "keep_local": "保留本地",
    "delete": "确认删除",
    "skip": "跳过",
}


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


class UpdateAuditReportDialog(QDialog):
    """Preview and optionally export the 3-way Update audit report as Markdown."""

    def __init__(self, report_md: str, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.report_md = report_md
        self.setWindowTitle("通信矩阵增量 Update 审计报告")
        self.resize(840, 620)

        layout = QVBoxLayout(self)
        self.browser = QTextBrowser()
        self.browser.setMarkdown(report_md)
        layout.addWidget(self.browser, 1)

        btn_row = QHBoxLayout()
        self.export_btn = QPushButton("导出 Markdown...")
        self.export_btn.clicked.connect(self._on_export)
        btn_row.addWidget(self.export_btn)
        btn_row.addStretch()

        close_box = QDialogButtonBox(QDialogButtonBox.Close)
        close_box.rejected.connect(self.reject)
        btn_row.addWidget(close_box)
        layout.addLayout(btn_row)

    def _on_export(self) -> None:
        out_path, _ = QFileDialog.getSaveFileName(
            self,
            "保存增量 Update 审计报告",
            "comm_update_audit_report.md",
            "Markdown Files (*.md);;All Files (*)",
        )
        if out_path:
            Path(out_path).write_text(self.report_md, encoding="utf-8")
            QMessageBox.information(self, "导出完成", f"审计报告已保存到：\n{out_path}")


class CommUpdateWorkflowWidget(QWidget):
    """Three-way Base vs Active vs New incremental communication update review widget."""

    config_changed = Signal()

    def __init__(self, service: CommunicationWorkbenchService, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.service = service
        self._current_plan: Optional[CommUpdatePlan] = None
        self._last_applied_plan: Optional[CommUpdatePlan] = None
        self._last_result: Optional[CommUpdateResult] = None
        self._last_report_md: str = ""
        self._visible_items: List[CommUpdateItem] = []
        self._setup_ui()
        self.reload()

    def _setup_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(6, 6, 6, 6)
        layout.setSpacing(6)

        # 1. Baseline status bar
        base_row = QHBoxLayout()
        self.baseline_label = QLabel("")
        self.baseline_label.setStyleSheet("font-weight: bold; color: #1f2328;")
        base_row.addWidget(self.baseline_label, 1)

        self.capture_baseline_btn = QPushButton("从当前 ECUC 建立基线")
        self.capture_baseline_btn.setToolTip(
            "将当前工程已配置通信栈记录为历史基线 (Base)，下次导入新版 DBC / Extract 时即可识别本地微调"
        )
        self.capture_baseline_btn.clicked.connect(self._on_capture_baseline)
        base_row.addWidget(self.capture_baseline_btn)
        layout.addLayout(base_row)

        # 2. Input source & options
        cfg_box = QGroupBox("新版矩阵来源与三方增量比对选项 (Base vs Active vs New)")
        cl = QVBoxLayout(cfg_box)

        src_row = QHBoxLayout()
        src_row.addWidget(QLabel("输入源:"))
        self.rb_dbc = QRadioButton(".dbc 文件")
        self.rb_dbc.setChecked(True)
        self.rb_extract = QRadioButton("System Extract 目录")
        src_row.addWidget(self.rb_dbc)
        src_row.addWidget(self.rb_extract)
        src_row.addStretch()
        cl.addLayout(src_row)

        file_row = QHBoxLayout()
        self.file_label = QLabel("新版 DBC:")
        file_row.addWidget(self.file_label)
        self.edit_source_path = QLineEdit()
        self.edit_source_path.setPlaceholderText("选择新版 .dbc 文件路径或 System Extract 目录...")
        self.edit_source_path.editingFinished.connect(self._load_source_metadata)
        file_row.addWidget(self.edit_source_path, 1)

        self.browse_btn = QPushButton("浏览...")
        self.browse_btn.clicked.connect(self._on_browse)
        file_row.addWidget(self.browse_btn)
        cl.addLayout(file_row)

        opt_row = QHBoxLayout()
        opt_row.addWidget(QLabel("本机 ECU:"))
        self.ecu_combo = QComboBox()
        opt_row.addWidget(self.ecu_combo)

        opt_row.addWidget(QLabel("目标通道:"))
        self.channel_combo = QComboBox()
        opt_row.addWidget(self.channel_combo)

        self.chk_include_diag = QCheckBox("包含诊断 TP")
        self.chk_include_diag.setChecked(False)
        opt_row.addWidget(self.chk_include_diag)

        self.chk_derive_ipdum = QCheckBox("复用派生 IpduM")
        self.chk_derive_ipdum.setChecked(True)
        opt_row.addWidget(self.chk_derive_ipdum)

        self.preview_btn = QPushButton("三方比对预览")
        self.preview_btn.clicked.connect(self._on_preview_update)
        opt_row.addWidget(self.preview_btn)

        self.apply_btn = QPushButton("执行增量合并")
        self.apply_btn.setEnabled(False)
        self.apply_btn.clicked.connect(self._on_apply_update)
        opt_row.addWidget(self.apply_btn)

        self.report_btn = QPushButton("查看/导出审计报告")
        self.report_btn.setEnabled(False)
        self.report_btn.clicked.connect(self._on_show_report)
        opt_row.addWidget(self.report_btn)
        cl.addLayout(opt_row)

        self.summary_label = QLabel("请选择新版 .dbc 或 System Extract 目录并点击「三方比对预览」。")
        self.summary_label.setStyleSheet("color: #57606a;")
        self.summary_label.setWordWrap(True)
        cl.addWidget(self.summary_label)
        layout.addWidget(cfg_box)

        # 3. Filter & bulk action bar
        filt_row = QHBoxLayout()
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("按报文 / 信号 / 影响路径过滤...")
        self.search_edit.textChanged.connect(self._render_item_table)
        filt_row.addWidget(self.search_edit, 1)

        self.kind_filter = QComboBox()
        self.kind_filter.addItems([
            "全部变更",
            "仅冲突 / 风险删除",
            "仅新增 / 更新",
            "仅本地保留 / 本地独有",
        ])
        self.kind_filter.currentTextChanged.connect(self._render_item_table)
        filt_row.addWidget(self.kind_filter)

        self.btn_accept_all_updates = QPushButton("上游更新全采用新矩阵")
        self.btn_accept_all_updates.clicked.connect(lambda: self._bulk_set(("add", "update"), "accept_new"))
        filt_row.addWidget(self.btn_accept_all_updates)

        self.btn_keep_conflicts_local = QPushButton("冲突全保留本地")
        self.btn_keep_conflicts_local.clicked.connect(lambda: self._bulk_set(("conflict", "delete_conflict"), "keep_local"))
        filt_row.addWidget(self.btn_keep_conflicts_local)

        self.btn_keep_all_deletes = QPushButton("移除项全保留本地")
        self.btn_keep_all_deletes.clicked.connect(lambda: self._bulk_set(("delete", "delete_conflict"), "keep_local"))
        filt_row.addWidget(self.btn_keep_all_deletes)
        layout.addLayout(filt_row)

        # 4. Splitter: Top items diff table + Bottom 3-column field inspector
        splitter = QSplitter(Qt.Vertical)

        self.item_table = QTableWidget(0, 8)
        self.item_table.setHorizontalHeaderLabels([
            "处理策略",
            "类型",
            "变更类别",
            "对象 / 信号",
            "方向 / CAN ID",
            "本地保留字段",
            "差异 / 冲突摘要",
            "下游影响",
        ])
        _configure_table(self.item_table)
        self.item_table.horizontalHeader().setSectionResizeMode(6, QHeaderView.Stretch)
        self.item_table.itemSelectionChanged.connect(self._on_item_selected)
        splitter.addWidget(self.item_table)

        field_box = QGroupBox("字段级 3-Way 差异对比 (旧基线 Base | 当前本地 Active | 新矩阵 New)")
        fl = QVBoxLayout(field_box)
        fl.setContentsMargins(6, 6, 6, 6)
        self.field_table = QTableWidget(0, 5)
        self.field_table.setHorizontalHeaderLabels([
            "参数字段",
            "旧基线 (Base)",
            "当前本地 (Active)",
            "新矩阵 (New)",
            "3-Way 判定",
        ])
        _configure_table(self.field_table)
        self.field_table.horizontalHeader().setSectionResizeMode(0, QHeaderView.Stretch)
        fl.addWidget(self.field_table)
        splitter.addWidget(field_box)
        splitter.setStretchFactor(0, 3)
        splitter.setStretchFactor(1, 2)
        layout.addWidget(splitter, 1)

        self.rb_dbc.toggled.connect(self._on_source_mode_changed)
        self.rb_extract.toggled.connect(self._on_source_mode_changed)
        self.edit_source_path.textChanged.connect(self._invalidate_plan)
        self.ecu_combo.currentIndexChanged.connect(self._invalidate_plan)
        self.channel_combo.currentIndexChanged.connect(self._invalidate_plan)
        self.chk_include_diag.toggled.connect(self._invalidate_plan)
        self.chk_derive_ipdum.toggled.connect(self._invalidate_plan)

    def _refresh_baseline_label(self) -> None:
        base = self.service.get_comm_matrix_baseline()
        if isinstance(base, dict):
            cnt = len(base.get("messages") or {})
            ts = base.get("updated_at") or "-"
            src = Path(base.get("source_path") or "").name or base.get("source_type") or "active"
            self.baseline_label.setText(f"当前通信基线：已记录（来源 {src}，共 {cnt} 条报文，时间 {ts}）")
            self.baseline_label.setStyleSheet("font-weight: bold; color: #1b7f37;")
        else:
            self.baseline_label.setText("当前通信基线：尚未建立（首次 3-Way Update 将以 2-Way 引导模式运行并保留已有条目）")
            self.baseline_label.setStyleSheet("font-weight: bold; color: #a65e00;")

    def reload(self) -> None:
        self._refresh_baseline_label()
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

    def _on_source_mode_changed(self) -> None:
        is_ext = self.rb_extract.isChecked()
        self.file_label.setText("新版 Extract:" if is_ext else "新版 DBC:")
        self.ecu_combo.setEditable(is_ext)
        self.chk_include_diag.setEnabled(not is_ext)
        self.chk_derive_ipdum.setEnabled(not is_ext)
        self.chk_derive_ipdum.setVisible(not is_ext)
        self._invalidate_plan()

    def _invalidate_plan(self) -> None:
        if self._current_plan is not None:
            self._current_plan = None
            self._last_result = None
            self._last_report_md = ""
            self._last_applied_plan = None
            self.apply_btn.setEnabled(False)
            self.report_btn.setEnabled(False)
            self.item_table.setRowCount(0)
            self.field_table.setRowCount(0)
            self.summary_label.setText("输入源或选项已变更，请重新点击「三方比对预览」。")

    def _on_browse(self) -> None:
        proj_path = getattr(self.service.project, "path", None)
        start = str(Path(proj_path).parent) if proj_path else str(Path.home())
        if self.rb_extract.isChecked():
            d = QFileDialog.getExistingDirectory(self, "选择新版 System Extract 目录", start)
            if d:
                self.edit_source_path.setText(d)
                self._load_source_metadata()
        else:
            f, _ = QFileDialog.getOpenFileName(self, "选择新版 DBC 文件", start, "DBC Files (*.dbc);;All Files (*)")
            if f:
                self.edit_source_path.setText(f)
                self._load_source_metadata()

    def _load_source_metadata(self) -> None:
        raw = self.edit_source_path.text().strip()
        if not raw:
            return
        prev = self.ecu_combo.currentText().strip()
        self.ecu_combo.blockSignals(True)
        try:
            if self.rb_extract.isChecked() and Path(raw).is_dir():
                from ...generator.rte.swc_parser import SwcSystemIndex

                idx = SwcSystemIndex.load_directory(Path(raw))
                self.ecu_combo.clear()
                names = (
                    sorted(set(getattr(idx, "ecu_instances", []) or []) | {s.short_name for s in idx.swc_types_by_name.values()})
                    if idx
                    else ["ECU"]
                )
                for n in names or ["ECU"]:
                    self.ecu_combo.addItem(n, n)
            elif Path(raw).is_file():
                db = DbcParser().parse_database(Path(raw))
                self.ecu_combo.clear()
                for n in db.ecu_nodes:
                    self.ecu_combo.addItem(n, n)
                if not prev and "MCU" in db.ecu_nodes:
                    prev = "MCU"
            if prev:
                found = self.ecu_combo.findText(prev)
                if found >= 0:
                    self.ecu_combo.setCurrentIndex(found)
                elif self.ecu_combo.isEditable():
                    self.ecu_combo.setEditText(prev)
        except Exception as exc:
            self.summary_label.setText(f"❌ 无法解析输入源：{exc}")
        finally:
            self.ecu_combo.blockSignals(False)

    def _on_capture_baseline(self) -> None:
        snap = self.service.capture_comm_matrix_baseline(
            ecu_node=self.ecu_combo.currentText().strip(),
            channel_name=self.channel_combo.currentData() or None,
        )
        self._refresh_baseline_label()
        self.config_changed.emit()
        self.summary_label.setText(
            f"已从当前 ECUC 建立通信基线（{len(snap.get('messages') or {})} 条报文）。"
        )

    def _on_preview_update(self, _checked: bool = False, *, preserve_last_result: bool = False) -> None:
        raw = self.edit_source_path.text().strip()
        if not raw:
            QMessageBox.warning(self, "三方比对预览", "请先选择新版 .dbc 文件或 System Extract 目录。")
            return
        is_ext = self.rb_extract.isChecked()
        if is_ext and not Path(raw).is_dir():
            QMessageBox.warning(self, "三方比对预览", f"System Extract 目录不存在：{raw}")
            return
        if (not is_ext) and not Path(raw).is_file():
            QMessageBox.warning(self, "三方比对预览", f"DBC 文件不存在：{raw}")
            return
        if self.ecu_combo.count() == 0:
            self._load_source_metadata()
        ecu_node = self.ecu_combo.currentText().strip()
        if not ecu_node:
            QMessageBox.warning(self, "三方比对预览", "请先选择本机 ECU 节点。")
            return

        if not preserve_last_result:
            self._last_result = None
            self._last_applied_plan = None
        plan = self.service.plan_comm_update(
            Path(raw),
            source_type="extract" if is_ext else "dbc",
            ecu_node=ecu_node,
            channel_name=self.channel_combo.currentData() or None,
            include_diag=self.chk_include_diag.isChecked(),
            derive_ipdum=self.chk_derive_ipdum.isChecked(),
        )
        self._current_plan = plan
        self._render_item_table()

        counts: Dict[str, int] = {}
        for it in plan.items:
            counts[it.change_kind] = counts.get(it.change_kind, 0) + 1
        base_tag = "3-Way 基线比对" if plan.has_baseline else "首次 2-Way 引导"
        self.summary_label.setText(
            f"{base_tag}完成：新增 {counts.get('add', 0)} | 更新 {counts.get('update', 0)} | "
            f"本地保留 {counts.get('local_preserved', 0)} | 冲突 {counts.get('conflict', 0)} | "
            f"拟删 {counts.get('delete', 0)} | 受影响删除 {counts.get('delete_conflict', 0)} | "
            f"仅本地 {counts.get('local_only', 0)}"
        )
        self.apply_btn.setEnabled(bool(plan.items))
        self.report_btn.setEnabled(True)

    def _allowed_resolutions(self, item: CommUpdateItem) -> List[str]:
        if item.change_kind in ("delete", "delete_conflict"):
            return ["keep_local", "delete", "skip"]
        if item.change_kind == "add":
            return ["accept_new", "skip"]
        if item.change_kind in ("local_only", "local_preserved", "unchanged"):
            return ["keep_local", "skip"]
        return ["accept_new", "keep_local", "skip"]

    def _render_item_table(self) -> None:
        if self._current_plan is None:
            self._visible_items = []
            self.item_table.setRowCount(0)
            self.field_table.setRowCount(0)
            return

        kw = self.search_edit.text().strip().lower()
        filt = self.kind_filter.currentText()
        visible: List[CommUpdateItem] = []
        for it in self._current_plan.items:
            if filt == "仅冲突 / 风险删除" and it.change_kind not in ("conflict", "delete_conflict"):
                continue
            if filt == "仅新增 / 更新" and it.change_kind not in ("add", "update", "delete"):
                continue
            if filt == "仅本地保留 / 本地独有" and it.change_kind not in ("local_preserved", "local_only"):
                continue
            if kw:
                hay = f"{it.display_name} {it.parent_name} {it.summary} {' '.join(it.impact_refs)}".lower()
                if kw not in hay:
                    continue
            visible.append(it)

        self._visible_items = visible
        self.item_table.setRowCount(len(visible))
        for r_idx, it in enumerate(visible):
            combo = QComboBox()
            for code in self._allowed_resolutions(it):
                combo.addItem(_RES_LABELS.get(code, code), code)
            idx_c = combo.findData(it.resolution)
            if idx_c >= 0:
                combo.setCurrentIndex(idx_c)
            combo.currentIndexChanged.connect(
                lambda _i, item_obj=it, cb=combo: self._on_resolution_changed(item_obj, str(cb.currentData()))
            )
            self.item_table.setCellWidget(r_idx, 0, combo)

            kind_lbl = {"message": "报文", "signal": "信号", "signal_group": "信号组"}.get(it.entity_kind, it.entity_kind)
            self.item_table.setItem(r_idx, 1, _ro_item(kind_lbl))

            badge, col = _CHANGE_BADGES.get(it.change_kind, (it.change_kind, _MUTED_COLOR))
            self.item_table.setItem(r_idx, 2, _ro_item(badge, color=col, bold=it.change_kind in ("conflict", "delete_conflict")))

            name_txt = f"{it.parent_name}.{it.display_name}" if it.parent_name else it.display_name
            self.item_table.setItem(r_idx, 3, _ro_item(name_txt, bold=it.entity_kind == "message"))
            dir_txt = f"{it.direction} {it.can_id_hex}".strip() or "-"
            self.item_table.setItem(r_idx, 4, _ro_item(dir_txt))

            pres_cnt = sum(1 for d in it.field_diffs if d.kind == "local_preserved")
            self.item_table.setItem(r_idx, 5, _ro_item(str(pres_cnt) if pres_cnt else "-", color=_OK_COLOR if pres_cnt else None))
            self.item_table.setItem(r_idx, 6, _ro_item(it.summary))
            self.item_table.setItem(
                r_idx,
                7,
                _ro_item(", ".join(it.impact_refs) or "-", color=_WARN_COLOR if it.impact_refs else None),
            )

        if visible:
            self.item_table.selectRow(0)
        else:
            self.field_table.setRowCount(0)

    def _on_resolution_changed(self, item: CommUpdateItem, resolution: str) -> None:
        item.resolution = resolution

    def _bulk_set(self, kinds: tuple, resolution: str) -> None:
        if self._current_plan is None:
            return
        for it in self._current_plan.items:
            if it.change_kind in kinds and resolution in self._allowed_resolutions(it):
                it.resolution = resolution
        self._render_item_table()

    def _on_item_selected(self) -> None:
        row = self.item_table.currentRow()
        if not (0 <= row < len(self._visible_items)):
            self.field_table.setRowCount(0)
            return
        it = self._visible_items[row]
        diffs = it.field_diffs
        self.field_table.setRowCount(len(diffs))
        for r_idx, d in enumerate(diffs):
            lbl, col = _FIELD_KIND_BADGES.get(d.kind, (d.kind, _MUTED_COLOR))
            self.field_table.setItem(r_idx, 0, _ro_item(d.field_label, bold=True))
            self.field_table.setItem(r_idx, 1, _ro_item(_format_val(d.base_value)))
            self.field_table.setItem(r_idx, 2, _ro_item(_format_val(d.active_value)))
            self.field_table.setItem(r_idx, 3, _ro_item(_format_val(d.new_value)))
            self.field_table.setItem(r_idx, 4, _ro_item(lbl, color=col, bold=d.kind == "conflict"))

    def _on_apply_update(self) -> None:
        if self._current_plan is None:
            return
        applied_plan = self._current_plan
        res = self.service.apply_comm_update(applied_plan)
        self._last_applied_plan = applied_plan
        self._last_result = res
        self._last_report_md = self.service.format_update_audit_report(self._current_plan, res)
        self._refresh_baseline_label()
        if res.skipped_locked or res.failed:
            lines = []
            if res.skipped_locked:
                lines.append("以下项受 Pre 锁跳过：\n" + "\n".join(res.skipped_locked[:5]))
            if res.failed:
                lines.append("以下项失败：\n" + "\n".join(res.failed[:5]))
            QMessageBox.warning(self, "部分增量合并受限", "\n\n".join(lines))
        else:
            QMessageBox.information(
                self,
                "增量合并完成",
                f"报文：+{res.added_messages} 新增 / ~{res.updated_messages} 更新 / -{res.deleted_messages} 删除\n"
                f"信号：+{res.added_signals} 新增 / ~{res.updated_signals} 更新 / -{res.deleted_signals} 删除\n"
                f"保留本地字段：{res.preserved_local_fields} 处 | 信号组：{res.updated_signal_groups}",
            )
        self.config_changed.emit()

    def _on_show_report(self) -> None:
        plan_for_report = (
            self._last_applied_plan
            if self._last_result is not None and self._last_applied_plan is not None
            else self._current_plan
        )
        if plan_for_report is None:
            return
        md = self.service.format_update_audit_report(plan_for_report, self._last_result)
        dlg = UpdateAuditReportDialog(md, self)
        dlg.exec()