"""Guided DaVinci Stage-1 Project Update dialog."""

from pathlib import Path
from typing import Any, Callable, Dict, List, Optional

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QColor
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QDialog,
    QFileDialog,
    QGroupBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPlainTextEdit,
    QPushButton,
    QTabWidget,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from ...core.project_update import (
    ProjectUpdateApplyResult,
    ProjectUpdatePreview,
    ProjectUpdateService,
)


class ProjectUpdateDialog(QDialog):
    """5-step DaVinci Stage-1 Project Update wizard integrating Comm merge + RTE sync + Solving."""

    update_applied = Signal(object)  # ProjectUpdateApplyResult

    def __init__(
        self,
        project: Any,
        parent: Optional[QWidget] = None,
        *,
        on_validate_and_collect: Optional[Callable[[], List[Any]]] = None,
        on_solve_message: Optional[Callable[[Any], bool]] = None,
        on_solve_all: Optional[Callable[[], None]] = None,
        on_show_differences: Optional[Callable[[], None]] = None,
    ) -> None:
        super().__init__(parent)
        self.project = project
        self._on_validate_and_collect = on_validate_and_collect
        self._on_solve_message = on_solve_message
        self._on_solve_all = on_solve_all
        self._on_show_differences = on_show_differences
        self._inventory = ProjectUpdateService.discover_inputs(project)
        self._preview: Optional[ProjectUpdatePreview] = None
        self._apply_result: Optional[ProjectUpdateApplyResult] = None
        self._resolution_combos: Dict[str, QComboBox] = {}

        proj_name = getattr(project, "name", "Project")
        self.setWindowTitle(f"Project Update 向导 (Stage 1) — {proj_name}")
        self.resize(1060, 700)
        self._setup_ui()

    def _setup_ui(self) -> None:
        root = QVBoxLayout(self)

        title = QLabel(
            "DaVinci 阶段 1：Project Update 流水线（输入发现 → 通信三路合并 [保留 User-Defined] → RTE/SWC 同步 → 自动修复与审计）"
        )
        title.setStyleSheet("font-weight: bold;")
        title.setWordWrap(True)
        root.addWidget(title)

        self.steps_tabs = QTabWidget()

        # Step 1: Inputs & Options
        step1 = QWidget()
        s1_layout = QVBoxLayout(step1)

        inv_box = QGroupBox("1. 已发现的工程输入源 (system / DBC / Extract)")
        inv_l = QVBoxLayout(inv_box)
        self.inputs_summary_label = QLabel(
            f"DBC: {len(self._inventory.dbc_files)} 个  |  "
            f"SWC / Extract ARXML: {len(self._inventory.swc_arxml_files)} 个  |  "
            f"BSW InternalBehavior ARXML: {len(self._inventory.ib_arxml_files)} 个"
        )
        inv_l.addWidget(self.inputs_summary_label)

        src_row = QHBoxLayout()
        src_row.addWidget(QLabel("通信矩阵 / Extract 源："))
        self.comm_source_combo = QComboBox()
        self.comm_source_combo.addItem("(仅执行 RTE / SWC 发现同步，不合并 DBC/Extract)", None)
        for p in self._inventory.dbc_files:
            self.comm_source_combo.addItem(f"DBC: {p.name}", str(p))
        for d in self._inventory.extract_dirs:
            self.comm_source_combo.addItem(f"System Extract 目录: {d}", str(d))
        if self._inventory.dbc_files:
            self.comm_source_combo.setCurrentIndex(1)
        src_row.addWidget(self.comm_source_combo, 1)

        self.browse_dbc_btn = QPushButton("选择 DBC 文件...")
        self.browse_dbc_btn.clicked.connect(self._browse_dbc)
        src_row.addWidget(self.browse_dbc_btn)

        self.browse_extract_btn = QPushButton("选择 Extract 目录...")
        self.browse_extract_btn.clicked.connect(self._browse_extract)
        src_row.addWidget(self.browse_extract_btn)
        inv_l.addLayout(src_row)

        ecu_row = QHBoxLayout()
        ecu_row.addWidget(QLabel("目标 ECU 节点 (可选):"))
        self.ecu_edit = QLineEdit()
        self.ecu_edit.setPlaceholderText("如 MCU / StartApplication (留空自动推导)")
        ecu_row.addWidget(self.ecu_edit, 1)
        inv_l.addLayout(ecu_row)
        s1_layout.addWidget(inv_box)

        opt_box = QGroupBox("更新范围选项")
        opt_l = QVBoxLayout(opt_box)
        self.chk_comm_merge = QCheckBox("执行通信三路增量合并（对比 Baseline 与 Active ECUC，默认保留 User-Defined 修改）")
        self.chk_comm_merge.setChecked(True)
        self.chk_sync_swcs = QCheckBox("从 Composition 自动登记未注册的 SWC 原型实例")
        self.chk_sync_swcs.setChecked(True)
        self.chk_sync_eas = QCheckBox("从 BSW InternalBehavior 自动补充缺失的 ExclusiveArea")
        self.chk_sync_eas.setChecked(True)
        self.chk_auto_data = QCheckBox("自动匹配同名 SWC S/R 端口与 ComSignal")
        self.chk_auto_data.setChecked(False)
        self.chk_auto_srv = QCheckBox("自动连接唯一/确定的服务端口（Client/Server / Mode）")
        self.chk_auto_srv.setChecked(False)
        for chk in (
            self.chk_comm_merge,
            self.chk_sync_swcs,
            self.chk_sync_eas,
            self.chk_auto_data,
            self.chk_auto_srv,
        ):
            opt_l.addWidget(chk)
        s1_layout.addWidget(opt_box)

        s1_btns = QHBoxLayout()
        s1_btns.addStretch()
        self.preview_btn = QPushButton("下一步：预演三路差异与同步计划 →")
        self.preview_btn.clicked.connect(self.run_preview)
        s1_btns.addWidget(self.preview_btn)
        s1_layout.addLayout(s1_btns)
        self.steps_tabs.addTab(step1, "1. 输入源与范围")

        # Step 2: Three-way Preview & Conflict Resolution
        step2 = QWidget()
        s2_layout = QVBoxLayout(step2)
        self.preview_summary_label = QLabel("请先在步骤 1 点击「预演三路差异与同步计划」")
        s2_layout.addWidget(self.preview_summary_label)

        self.diff_table = QTableWidget(0, 5)
        self.diff_table.setHorizontalHeaderLabels(["类别", "对象", "差异性质", "详情摘要", "冲突策略"])
        self.diff_table.horizontalHeader().setSectionResizeMode(3, QHeaderView.Stretch)
        s2_layout.addWidget(self.diff_table, 1)

        s2_btns = QHBoxLayout()
        s2_btns.addStretch()
        self.apply_btn = QPushButton("⚡ 执行 Project Update (可撤销) →")
        self.apply_btn.setEnabled(False)
        self.apply_btn.clicked.connect(self.apply_update)
        s2_btns.addWidget(self.apply_btn)
        s2_layout.addLayout(s2_btns)
        self.steps_tabs.addTab(step2, "2. 三路合并预演")

        # Step 3: Post-Update Validation & Solving Actions
        step3 = QWidget()
        s3_layout = QVBoxLayout(step3)
        s3_top = QHBoxLayout()
        self.post_val_label = QLabel("尚未执行更新")
        s3_top.addWidget(self.post_val_label, 1)
        self.solve_all_btn = QPushButton("⚡ 执行全部可用修复")
        self.solve_all_btn.setEnabled(False)
        self.solve_all_btn.clicked.connect(self._handle_solve_all)
        s3_top.addWidget(self.solve_all_btn)
        s3_layout.addLayout(s3_top)

        self.solving_table = QTableWidget(0, 4)
        self.solving_table.setHorizontalHeaderLabels(["级别", "规则", "问题描述", "快捷修复"])
        self.solving_table.horizontalHeader().setSectionResizeMode(2, QHeaderView.Stretch)
        s3_layout.addWidget(self.solving_table, 1)
        self.steps_tabs.addTab(step3, "3. 更新后校验与 Solving Actions")

        # Step 4: Audit Report
        step4 = QWidget()
        s4_layout = QVBoxLayout(step4)
        self.audit_edit = QPlainTextEdit()
        self.audit_edit.setReadOnly(True)
        s4_layout.addWidget(self.audit_edit, 1)
        s4_btns = QHBoxLayout()
        self.open_diff_dock_btn = QPushButton("在 Difference Details 中查看差异")
        self.open_diff_dock_btn.setEnabled(False)
        self.open_diff_dock_btn.clicked.connect(self._handle_open_diff_dock)
        s4_btns.addWidget(self.open_diff_dock_btn)
        s4_btns.addStretch()
        s4_layout.addLayout(s4_btns)
        self.steps_tabs.addTab(step4, "4. 审计报告")

        root.addWidget(self.steps_tabs, 1)

        footer = QHBoxLayout()
        footer.addStretch()
        self.close_btn = QPushButton("关闭")
        self.close_btn.clicked.connect(self.accept)
        footer.addWidget(self.close_btn)
        root.addLayout(footer)

    def _browse_dbc(self) -> None:
        fp, _ = QFileDialog.getOpenFileName(self, "选择 DBC 文件", "", "DBC Files (*.dbc);;All Files (*)")
        if fp:
            self.comm_source_combo.addItem(f"DBC: {Path(fp).name}", fp)
            self.comm_source_combo.setCurrentIndex(self.comm_source_combo.count() - 1)

    def _browse_extract(self) -> None:
        dp = QFileDialog.getExistingDirectory(self, "选择包含 System Extract ARXML 的目录")
        if dp:
            self.comm_source_combo.addItem(f"System Extract 目录: {dp}", dp)
            self.comm_source_combo.setCurrentIndex(self.comm_source_combo.count() - 1)

    def run_preview(self) -> ProjectUpdatePreview:
        src_data = self.comm_source_combo.currentData()
        src_path = Path(src_data) if src_data else None
        preview = ProjectUpdateService.preview_update(
            self.project,
            comm_source=src_path,
            ecu_node=self.ecu_edit.text().strip(),
            include_comm_merge=self.chk_comm_merge.isChecked(),
            include_rte_sync=True,
        )
        self._preview = preview
        self._resolution_combos.clear()
        self.diff_table.setRowCount(0)

        rows_data: List[tuple] = []
        if preview.comm_plan is not None:
            for item in preview.comm_plan.items:
                if item.change_kind == "unchanged":
                    continue
                rows_data.append((
                    item.entity_kind,
                    item.display_name,
                    item.change_kind,
                    item.summary or ", ".join(f"{fd.label}" for fd in item.field_diffs),
                    item,
                ))

        for swc in preview.unregistered_swcs:
            rows_data.append(("SWC", swc, "discover", "Composition 中存在但未登记到 RteSwComponentInstance", None))
        if preview.missing_ea_count > 0:
            rows_data.append((
                "BSW EA",
                f"{preview.missing_ea_count} 项",
                "sync",
                "BSW InternalBehavior 中声明但尚未在 Rte ECUC 同步的临界区",
                None,
            ))

        self.diff_table.setRowCount(len(rows_data))
        for r_idx, (kind, name, chg, summary, item) in enumerate(rows_data):
            self.diff_table.setItem(r_idx, 0, QTableWidgetItem(kind))
            self.diff_table.setItem(r_idx, 1, QTableWidgetItem(name))
            chg_it = QTableWidgetItem(chg)
            if chg in ("conflict", "delete_conflict"):
                chg_it.setForeground(QColor("#b00020"))
            elif chg == "local_preserved":
                chg_it.setForeground(QColor("#0969da"))
            self.diff_table.setItem(r_idx, 2, chg_it)
            self.diff_table.setItem(r_idx, 3, QTableWidgetItem(summary))

            if item is not None:
                combo = QComboBox()
                combo.addItem("保留用户修改 (User-Defined)", "keep_local")
                combo.addItem("采用新输入", "accept_new")
                combo.addItem("跳过", "skip")
                default_res = "keep_local" if chg in ("conflict", "delete_conflict", "local_preserved") else item.resolution
                c_idx = combo.findData(default_res)
                if c_idx >= 0:
                    combo.setCurrentIndex(c_idx)
                self._resolution_combos[item.item_id] = combo
                self.diff_table.setCellWidget(r_idx, 4, combo)
            else:
                self.diff_table.setItem(r_idx, 4, QTableWidgetItem("自动同步"))

        comm_cnt = len([1 for r in rows_data if r[4] is not None])
        self.preview_summary_label.setText(
            f"预演完成：通信变更 {comm_cnt} 项 | 未登记 SWC {len(preview.unregistered_swcs)} 个 | 缺失临界区 {preview.missing_ea_count} 项"
            + (f" | 提示：{'; '.join(preview.notes)}" if preview.notes else "")
        )
        self.apply_btn.setEnabled(True)
        self.steps_tabs.setCurrentIndex(1)
        return preview

    def apply_update(self) -> Optional[ProjectUpdateApplyResult]:
        if self._preview is None:
            self.run_preview()
        if self._preview is None:
            return None

        resolutions = {
            item_id: combo.currentData()
            for item_id, combo in self._resolution_combos.items()
            if combo.currentData() is not None
        }
        result = ProjectUpdateService.apply_update(
            self.project,
            self._preview,
            comm_resolutions=resolutions,
            sync_swcs=self.chk_sync_swcs.isChecked(),
            sync_eas=self.chk_sync_eas.isChecked(),
            auto_match_data=self.chk_auto_data.isChecked(),
            auto_connect_services=self.chk_auto_srv.isChecked(),
        )
        self._apply_result = result
        self.audit_edit.setPlainText(result.audit_text)
        self.open_diff_dock_btn.setEnabled(True)
        self.update_applied.emit(result)
        self._refresh_post_validation()
        self.steps_tabs.setCurrentIndex(2 if self.solving_table.rowCount() > 0 else 3)
        return result

    def _refresh_post_validation(self) -> None:
        self.solving_table.setRowCount(0)
        if not callable(self._on_validate_and_collect):
            self.post_val_label.setText("更新已完成。")
            self.solve_all_btn.setEnabled(False)
            return

        messages = self._on_validate_and_collect() or []
        actionable = [m for m in messages if getattr(m, "solving_action_id", None)]
        auto_cnt = sum(
            1
            for m in actionable
            if getattr(m, "solving_action_id", None) not in ("goto_tab", "rescan_inputs")
        )
        self.post_val_label.setText(
            f"更新后校验：{len(messages)} 条消息，其中 {auto_cnt} 项支持一键修复"
        )
        self.solve_all_btn.setEnabled(auto_cnt > 0 and callable(self._on_solve_all))

        self.solving_table.setRowCount(len(messages))
        for row_idx, msg in enumerate(messages):
            sev = getattr(getattr(msg, "severity", None), "value", "info").upper()
            self.solving_table.setItem(row_idx, 0, QTableWidgetItem(sev))
            self.solving_table.setItem(row_idx, 1, QTableWidgetItem(getattr(msg, "rule_name", "")))
            self.solving_table.setItem(row_idx, 2, QTableWidgetItem(getattr(msg, "message", "")))
            aid = getattr(msg, "solving_action_id", None)
            if aid and callable(self._on_solve_message):
                btn = QPushButton(getattr(msg, "solving_action_label", None) or "⚡ 修复")
                btn.clicked.connect(lambda _c=False, m=msg: self._handle_solve_one(m))
                self.solving_table.setCellWidget(row_idx, 3, btn)

    def _handle_solve_one(self, msg: Any) -> None:
        if callable(self._on_solve_message):
            self._on_solve_message(msg)
            self._refresh_post_validation()

    def _handle_solve_all(self) -> None:
        if callable(self._on_solve_all):
            self._on_solve_all()
            self._refresh_post_validation()

    def _handle_open_diff_dock(self) -> None:
        if callable(self._on_show_differences):
            self._on_show_differences()
        self.accept()
