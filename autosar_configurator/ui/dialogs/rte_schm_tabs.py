"""Tabs 2 & 3 of the RTE / SchM Configuration Workbench."""

from typing import Dict, List, Optional, Tuple

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QColor
from PySide6.QtWidgets import (
    QAbstractItemView,
    QCheckBox,
    QComboBox,
    QGroupBox,
    QHBoxLayout,
    QHeaderView,
    QInputDialog,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QSplitter,
    QTableWidget,
    QTableWidgetItem,
    QTreeWidget,
    QTreeWidgetItem,
    QVBoxLayout,
    QWidget,
)

from ...core.config_manager import PreLockedError
from ...generator.rte.workbench_service import (
    BswInstanceRow,
    BswSchedulableEntityRow,
    EA_MECHANISMS,
    ExclusiveAreaRow,
    OsActivationInfo,
    RteWorkbenchService,
    TaskEventMappingRow,
    format_period_label,
)

_ALL_MODULES = "全部模块"
_ERROR_COLOR = QColor("#b00020")
_WARN_COLOR = QColor("#a65e00")
_OK_COLOR = QColor("#1b7f37")
_MUTED_COLOR = QColor("#666666")

EA_MECHANISM_DISPLAY: Dict[str, Tuple[str, str]] = {
    "ALL_INTERRUPT_BLOCKING": (
        "ALL_INTERRUPT_BLOCKING（关全部中断·默认）",
        "SuspendAllInterrupts / ResumeAllInterrupts：关闭全部中断（含 Cat1/Cat2），单核默认最安全",
    ),
    "OS_INTERRUPT_BLOCKING": (
        "OS_INTERRUPT_BLOCKING（关 OS 中断）",
        "SuspendOSInterrupts / ResumeOSInterrupts：仅关闭 Cat2 OS 中断，不阻塞高频 Cat1 中断",
    ),
    "OS_RESOURCE": (
        "OS_RESOURCE（OS 资源锁）",
        "GetResource / ReleaseResource：基于优先级天花板保护任务间并发，需选择 OsResource",
    ),
    "OS_SPINLOCK": (
        "OS_SPINLOCK（多核自旋锁）",
        "GetSpinlock / ReleaseSpinlock：用于多核间共享数据互斥，需选择 OsSpinlock",
    ),
    "COOPERATIVE_RUNNABLE_PLACEMENT": (
        "COOPERATIVE_RUNNABLE_PLACEMENT（协作式无锁）",
        "依赖协作式调度保证不并发，生成空宏 ((void)0)",
    ),
    "NONE": (
        "NONE（无保护）",
        "不加任何保护 ((void)0)，仅用于确认无并发访问的场景",
    ),
    "CUSTOM": (
        "CUSTOM（自定义函数）",
        "始终生成 SchM_Enter_*/Exit_* 函数声明，由集成工程师在外部 C 文件中手写锁实现",
    ),
}


def _populate_mechanism_combo(combo: QComboBox) -> None:
    for mech in EA_MECHANISMS:
        label, tooltip = EA_MECHANISM_DISPLAY.get(mech, (mech, ""))
        idx = combo.count()
        combo.addItem(label, mech)
        if tooltip:
            combo.setItemData(idx, tooltip, Qt.ToolTipRole)


def _centered_checkbox(checked: bool) -> Tuple[QWidget, QCheckBox]:
    container = QWidget()
    layout = QHBoxLayout(container)
    layout.setContentsMargins(0, 0, 0, 0)
    layout.setAlignment(Qt.AlignCenter)
    checkbox = QCheckBox()
    checkbox.setChecked(checked)
    layout.addWidget(checkbox)
    return container, checkbox


_format_period = format_period_label

_BSW_STATUS_LABELS = {
    "active": ("活跃 (将生成 SchM)", _OK_COLOR),
    "unloaded": ("未加载 (将跳过)", _ERROR_COLOR),
    "unregistered": ("未在 Rte 注册", _WARN_COLOR),
}


def _event_kind_badge(event_kind: str) -> str:
    kind = (event_kind or "").upper()
    if kind == "DATA-RECEIVED-EVENT":
        return "[DRE]"
    if kind == "SWC-MODE-SWITCH-EVENT":
        return "[ModeSw]"
    if kind in ("TIMING-EVENT", "BSW-TIMING-EVENT"):
        return "[Timing]"
    if kind == "INIT-EVENT":
        return "[Init]"
    if kind == "OPERATION-INVOKED-EVENT":
        return "[OIE]"
    if kind in ("BACKGROUND-EVENT", "BSW-BACKGROUND-EVENT"):
        return "[Bg]"
    return ""


class BswInstancesTab(QWidget):
    """Manage BSW module instances and sync with loaded modules / IB metadata."""

    config_changed = Signal()

    def __init__(self, service: RteWorkbenchService, parent=None) -> None:
        super().__init__(parent)
        self.service = service
        self._rows: List[BswInstanceRow] = []

        outer = QVBoxLayout(self)

        top = QHBoxLayout()
        self.add_btn = QPushButton("添加到 Rte 实例")
        self.add_btn.setEnabled(False)
        self.add_btn.clicked.connect(self._on_add_selected)
        top.addWidget(self.add_btn)

        self.remove_btn = QPushButton("移除实例")
        self.remove_btn.setEnabled(False)
        self.remove_btn.clicked.connect(self._on_remove_selected)
        top.addWidget(self.remove_btn)

        top.addSpacing(8)
        self.chk_sync_ea = QCheckBox("补齐缺失临界区")
        self.chk_sync_ea.setChecked(True)
        top.addWidget(self.chk_sync_ea)

        self.chk_add_missing = QCheckBox("补齐未注册 BSW 模块")
        self.chk_add_missing.setChecked(False)
        top.addWidget(self.chk_add_missing)

        self.chk_clean_unloaded = QCheckBox("清理未加载实例")
        self.chk_clean_unloaded.setChecked(False)
        top.addWidget(self.chk_clean_unloaded)

        self.sync_btn = QPushButton("一键同步")
        self.sync_btn.clicked.connect(self._on_sync)
        top.addWidget(self.sync_btn)

        top.addStretch()
        self.summary_label = QLabel("")
        self.summary_label.setStyleSheet("color: gray;")
        top.addWidget(self.summary_label)
        outer.addLayout(top)

        self.table = QTableWidget(0, 8)
        self.table.setHorizontalHeaderLabels([
            "模块",
            "状态",
            "SchM API 名称",
            "MemMap 头文件",
            "调度实体",
            "临界区 (已配/IB)",
            "Task 映射",
            "IB 来源",
        ])
        self.table.verticalHeader().setVisible(False)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setSelectionMode(QAbstractItemView.SingleSelection)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Interactive)
        for col, width in enumerate((100, 130, 140, 175, 70, 110, 75, 200)):
            self.table.setColumnWidth(col, width)
        self.table.itemSelectionChanged.connect(self._update_buttons)
        outer.addWidget(self.table, 1)

        self.reload()

    def reload(self) -> None:
        self._rows = self.service.list_bsw_instance_rows()
        self.table.setRowCount(len(self._rows))

        active_cnt = sum(1 for r in self._rows if r.status == "active")
        unloaded_cnt = sum(1 for r in self._rows if r.status == "unloaded")
        unreg_cnt = sum(1 for r in self._rows if r.status == "unregistered")
        self.summary_label.setText(
            f"活跃 {active_cnt} | 未加载 {unloaded_cnt} | 未注册 {unreg_cnt}"
        )

        for r_idx, row in enumerate(self._rows):
            mod_item = QTableWidgetItem(row.module_name)
            mod_item.setData(Qt.UserRole, row)
            self.table.setItem(r_idx, 0, mod_item)

            st_text, st_color = _BSW_STATUS_LABELS.get(row.status, (row.status, QColor("black")))
            st_item = QTableWidgetItem(st_text)
            st_item.setForeground(st_color)
            self.table.setItem(r_idx, 1, st_item)

            self.table.setItem(r_idx, 2, QTableWidgetItem(row.api_name))
            self.table.setItem(r_idx, 3, QTableWidgetItem(row.memmap_header))
            self.table.setItem(r_idx, 4, QTableWidgetItem(str(row.entity_count)))
            self.table.setItem(r_idx, 5, QTableWidgetItem(f"{row.ea_configured_count} / {row.ea_ib_count}"))
            self.table.setItem(r_idx, 6, QTableWidgetItem(str(row.mapping_count)))
            self.table.setItem(r_idx, 7, QTableWidgetItem(row.ib_source or "-"))

        self._update_buttons()

    def _selected_row(self) -> Optional[BswInstanceRow]:
        r_idx = self.table.currentRow()
        if r_idx < 0:
            return None
        item = self.table.item(r_idx, 0)
        return item.data(Qt.UserRole) if item is not None else None

    def _update_buttons(self) -> None:
        row = self._selected_row()
        self.add_btn.setEnabled(row is not None and row.status == "unregistered")
        self.remove_btn.setEnabled(row is not None and row.status in ("active", "unloaded"))

    def _on_add_selected(self) -> None:
        row = self._selected_row()
        if row is None or row.status != "unregistered":
            return
        try:
            self.service.add_bsw_instance(row.module_name, populate_exclusive_areas=True)
        except PreLockedError as exc:
            QMessageBox.warning(self, "受基线 Pre 锁保护", f"无法添加实例 '{row.module_name}'：\n{exc}")
            return
        self.reload()
        self.config_changed.emit()

    def _on_remove_selected(self) -> None:
        row = self._selected_row()
        if row is None or row.status not in ("active", "unloaded"):
            return
        try:
            removed = self.service.remove_bsw_instance(row.instance_name)
        except PreLockedError as exc:
            QMessageBox.warning(self, "受基线 Pre 锁保护", f"无法移除实例 '{row.instance_name}'：\n{exc}")
            return
        if removed:
            self.reload()
            self.config_changed.emit()

    def _on_sync(self) -> None:
        from PySide6.QtWidgets import QDialog

        from .auto_fix_confirm_dialog import AutoFixConfirmDialog, AutoFixItem

        add_missing = self.chk_add_missing.isChecked()
        sync_ea = self.chk_sync_ea.isChecked()
        clean_unloaded = self.chk_clean_unloaded.isChecked()

        rows = self.service.list_bsw_instance_rows()
        plan_lines: List[str] = []
        if add_missing:
            unreg = [r.module_name for r in rows if r.status == "unregistered"]
            if unreg:
                plan_lines.extend(f"• 新增未注册的 RteBswModuleInstance：{name}" for name in unreg[:15])
                if len(unreg) > 15:
                    plan_lines.append(f"• …… 以及另外 {len(unreg) - 15} 个未注册模块")
            else:
                plan_lines.append("• 新增未注册模块：当前无未注册 BSW 模块")
        if sync_ea:
            plan_lines.extend(self.service.preview_solving_action("sync_missing_ea"))
        if clean_unloaded:
            plan_lines.extend(self.service.preview_solving_action("clean_unloaded_bsw"))
        if not plan_lines:
            plan_lines.append("• 当前未勾选任何同步选项（不会修改配置）")

        opts = [
            label
            for flag, label in (
                (add_missing, "新增未注册模块"),
                (sync_ea, "同步缺失临界区"),
                (clean_unloaded, "清理未加载实例"),
            )
            if flag
        ]
        item = AutoFixItem(
            item_id="rte:sync_bsw_instances",
            title="一键同步 BSW 实例与临界区",
            severity="warning",
            code="BSW_INSTANCE_SYNC",
            module_name="Rte",
            location="/Rte",
            cause=f"根据已勾选的同步选项（{'、'.join(opts) or '无'}），将 Rte 中的 BSW 实例及临界区与当前已加载模块和 IB 对齐。",
            plan="预期具体变更：\n" + "\n".join(plan_lines),
            risk_note="仅修改工作台内存中的 Rte 配置，点「确定」提交到撤销栈（Ctrl+Z 可回退），点「取消」或「恢复」可回滚；受 Pre 锁保护的条目将被跳过。",
        )
        dialog = AutoFixConfirmDialog([item], batch=False, parent=self)
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return

        summary = self.service.sync_bsw_instances(
            add_missing_modules=add_missing,
            sync_exclusive_areas=sync_ea,
            remove_unloaded=clean_unloaded,
        )
        self.reload()
        changed = bool(
            summary.added_instances or summary.added_exclusive_areas or summary.removed_instances
        )
        if changed:
            self.config_changed.emit()
        msg = (
            f"新增实例 {summary.added_instances} 个，"
            f"补齐临界区 {summary.added_exclusive_areas} 项，"
            f"清理未加载实例 {summary.removed_instances} 个。"
        )
        if summary.skipped_locked:
            msg += f"\n\n跳过受 Pre 锁保护项：{len(summary.skipped_locked)} 处。"
        QMessageBox.information(self, "BSW 实例同步", msg)


class ExclusiveAreasTab(QWidget):
    """Tab 2: Matrix editor for BSW SchM ExclusiveAreas."""

    config_changed = Signal()

    def __init__(self, service: RteWorkbenchService, parent=None) -> None:
        super().__init__(parent)
        self.service = service
        self._reloading = False
        self._rows: List[ExclusiveAreaRow] = []

        outer = QVBoxLayout(self)

        # Filter + action bar
        top = QHBoxLayout()
        top.addWidget(QLabel("模块："))
        self.module_filter = QComboBox()
        self.module_filter.addItem(_ALL_MODULES, None)
        self.module_filter.currentIndexChanged.connect(self._apply_filter_display)
        top.addWidget(self.module_filter)

        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("按 ExclusiveArea / 模块搜索...")
        self.search_edit.textChanged.connect(self._apply_filter_display)
        top.addWidget(self.search_edit, 1)

        self.only_issues_check = QCheckBox("仅看未配置/有错误")
        self.only_issues_check.stateChanged.connect(self._apply_filter_display)
        top.addWidget(self.only_issues_check)

        self.sync_btn = QPushButton("同步缺失临界区")
        self.sync_btn.clicked.connect(self._on_sync_missing)
        top.addWidget(self.sync_btn)
        outer.addLayout(top)

        batch_bar = QHBoxLayout()
        batch_bar.addWidget(QLabel("选中行批量设置保护机制："))
        self.batch_mech_combo = QComboBox()
        self.batch_mech_combo.setMinimumWidth(265)
        _populate_mechanism_combo(self.batch_mech_combo)
        self.batch_mech_combo.currentIndexChanged.connect(self._sync_batch_target_combo)
        batch_bar.addWidget(self.batch_mech_combo)

        self.batch_target_combo = QComboBox()
        self.batch_target_combo.setMinimumWidth(160)
        batch_bar.addWidget(self.batch_target_combo)

        self.batch_apply_btn = QPushButton("应用到选中行")
        self.batch_apply_btn.clicked.connect(self._on_batch_apply)
        batch_bar.addWidget(self.batch_apply_btn)
        batch_bar.addStretch()
        self.summary_label = QLabel("")
        self.summary_label.setStyleSheet("color: gray;")
        batch_bar.addWidget(self.summary_label)
        outer.addLayout(batch_bar)

        self.table = QTableWidget(0, 8)
        self.table.setHorizontalHeaderLabels([
            "模块",
            "API 名称",
            "ExclusiveArea",
            "来源",
            "保护机制",
            "OsResource / OsSpinlock",
            "生成函数",
            "状态/校验",
        ])
        self.table.verticalHeader().setVisible(False)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setSelectionMode(QAbstractItemView.ExtendedSelection)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Interactive)
        for col, width in enumerate((95, 145, 220, 95, 275, 175, 75, 190)):
            self.table.setColumnWidth(col, width)
        outer.addWidget(self.table, 1)

        self.reload()

    def reload(self) -> None:
        self._reloading = True
        try:
            self._rows = self.service.list_exclusive_area_rows()
            self._row_by_key: Dict[Tuple[str, str], ExclusiveAreaRow] = {
                (r.instance_name, r.ea_name): r for r in self._rows
            }
            os_resources = self.service.list_os_resources()
            os_spinlocks = self.service.list_os_spinlocks()
            self._os_resources = os_resources
            self._os_spinlocks = os_spinlocks

            prev_mod = self.module_filter.currentData()
            mods = sorted({r.module_name for r in self._rows})
            self.module_filter.clear()
            self.module_filter.addItem(_ALL_MODULES, None)
            for mod in mods:
                self.module_filter.addItem(mod, mod)
            if prev_mod in mods:
                self.module_filter.setCurrentIndex(self.module_filter.findData(prev_mod))

            self._sync_batch_target_combo()
            self._populate_table()
        finally:
            self._reloading = False

    def _sync_batch_target_combo(self) -> None:
        mech = self.batch_mech_combo.currentData() or self.batch_mech_combo.currentText()
        self.batch_mech_combo.setToolTip(EA_MECHANISM_DISPLAY.get(mech, (mech, ""))[1])
        self.batch_target_combo.clear()
        if mech == "OS_RESOURCE":
            self.batch_target_combo.setEnabled(True)
            self.batch_target_combo.addItem("(请选择 OsResource)", "")
            for name in getattr(self, "_os_resources", []):
                self.batch_target_combo.addItem(name, name)
        elif mech == "OS_SPINLOCK":
            self.batch_target_combo.setEnabled(True)
            self.batch_target_combo.addItem("(请选择 OsSpinlock)", "")
            for name in getattr(self, "_os_spinlocks", []):
                self.batch_target_combo.addItem(name, name)
        else:
            self.batch_target_combo.setEnabled(False)
            self.batch_target_combo.addItem("-", "")

    def _apply_filter_display(self) -> None:
        if self._reloading:
            return
        self._reloading = True
        try:
            self._populate_table()
        finally:
            self._reloading = False

    def _filtered_rows(self) -> List[ExclusiveAreaRow]:
        mod_filter = self.module_filter.currentData()
        query = self.search_edit.text().strip().lower()
        only_issues = self.only_issues_check.isChecked()
        filtered: List[ExclusiveAreaRow] = []
        for row in self._rows:
            if mod_filter and row.module_name != mod_filter:
                continue
            if only_issues and row.configured and not row.validation_error:
                continue
            if query and query not in row.ea_name.lower() and query not in row.module_name.lower() and query not in row.api_name.lower():
                continue
            filtered.append(row)
        return filtered

    def _refresh_summary_label(self) -> None:
        err_count = sum(1 for r in self._rows if r.validation_error)
        unconf_count = sum(1 for r in self._rows if not r.configured)
        self.summary_label.setText(
            f"共 {len(self._rows)} 项 | 未同步 {unconf_count} | 错误 {err_count}"
        )

    @staticmethod
    def _apply_gen_checkbox_rule(gen_chk: QCheckBox, mechanism: str, generate_function: bool) -> None:
        if mechanism == "CUSTOM":
            gen_chk.setChecked(True)
            gen_chk.setEnabled(False)
            gen_chk.setToolTip("CUSTOM 机制始终生成函数声明")
        else:
            gen_chk.setEnabled(True)
            gen_chk.setToolTip("")
            gen_chk.setChecked(bool(generate_function))

    def _find_table_row_by_key(self, inst_name: str, ea_name: str) -> Optional[int]:
        for r in range(self.table.rowCount()):
            item = self.table.item(r, 0)
            if item is not None:
                data = item.data(Qt.UserRole)
                if data and (data[0], data[1]) == (inst_name, ea_name):
                    return r
        return None

    def _apply_row_visuals(
        self,
        r_idx: int,
        row: ExclusiveAreaRow,
        mech_combo: QComboBox,
        target_combo: QComboBox,
        gen_chk: QCheckBox,
        *,
        rebuild_target: bool = True,
    ) -> None:
        src_item = QTableWidgetItem("ECUC" if row.configured else "仅 IB (待同步)")
        if not row.configured:
            src_item.setForeground(_WARN_COLOR)
        self.table.setItem(r_idx, 3, src_item)

        if mech_combo.findData(row.mechanism) < 0:
            mech_combo.addItem(row.mechanism, row.mechanism)
        mech_combo.setCurrentIndex(mech_combo.findData(row.mechanism))
        mech_combo.setToolTip(EA_MECHANISM_DISPLAY.get(row.mechanism, (row.mechanism, ""))[1])

        if rebuild_target:
            self._configure_target_combo(target_combo, row.mechanism, row.os_resource, row.os_spinlock)

        self._apply_gen_checkbox_rule(gen_chk, row.mechanism, row.generate_function)

        if row.validation_error:
            st_item = QTableWidgetItem(row.validation_error)
            st_item.setForeground(_ERROR_COLOR)
        elif not row.configured:
            st_item = QTableWidgetItem("将按 IB 默认生成")
            st_item.setForeground(_WARN_COLOR)
        else:
            st_item = QTableWidgetItem("正常")
            st_item.setForeground(_OK_COLOR)
        self.table.setItem(r_idx, 7, st_item)

    def _populate_table(self) -> None:
        scroll_val = self.table.verticalScrollBar().value()
        filtered = self._filtered_rows()
        self.table.setRowCount(len(filtered))

        self._refresh_summary_label()

        for r_idx, row in enumerate(filtered):
            mod_item = QTableWidgetItem(row.module_name)
            mod_item.setData(Qt.UserRole, (row.instance_name, row.ea_name, row.ea_ref))
            self.table.setItem(r_idx, 0, mod_item)
            self.table.setItem(r_idx, 1, QTableWidgetItem(row.api_name))
            self.table.setItem(r_idx, 2, QTableWidgetItem(row.ea_name))

            mech_combo = QComboBox()
            _populate_mechanism_combo(mech_combo)
            self.table.setCellWidget(r_idx, 4, mech_combo)

            target_combo = QComboBox()
            self.table.setCellWidget(r_idx, 5, target_combo)

            chk_wrapper, gen_chk = _centered_checkbox(row.generate_function)
            self.table.setCellWidget(r_idx, 6, chk_wrapper)

            self._apply_row_visuals(r_idx, row, mech_combo, target_combo, gen_chk, rebuild_target=True)

            inst_name = row.instance_name
            ea_name = row.ea_name
            ea_ref = row.ea_ref

            def _commit(_val=None, i=inst_name, e=ea_name, ref=ea_ref, mc=mech_combo, tc=target_combo, gc=gen_chk):
                if self._reloading:
                    return
                prev_row = getattr(self, "_row_by_key", {}).get((i, e))
                mech_val = mc.currentData() or mc.currentText()
                tgt_val = tc.currentData() or ""
                os_res = tgt_val if (mech_val == "OS_RESOURCE" and tgt_val) else None
                os_spin = tgt_val if (mech_val == "OS_SPINLOCK" and tgt_val) else None
                gen_fn_val = True if mech_val == "CUSTOM" else gc.isChecked()
                try:
                    self.service.update_exclusive_area(
                        i,
                        e,
                        mechanism=mech_val,
                        os_resource=os_res,
                        os_spinlock=os_spin,
                        generate_function=gen_fn_val,
                        ea_ref=ref,
                    )
                except PreLockedError as exc:
                    QMessageBox.warning(
                        self,
                        "受基线 Pre 锁保护",
                        f"无法修改临界区 '{e}'：\n{exc}\n\n请先在主界面属性面板中解锁对应 Pre 项。",
                    )
                    if prev_row is not None:
                        r_pos = self._find_table_row_by_key(i, e)
                        if r_pos is not None:
                            self._reloading = True
                            try:
                                self._apply_row_visuals(r_pos, prev_row, mc, tc, gc, rebuild_target=True)
                            finally:
                                self._reloading = False
                    return

                # Refresh backing row cache cleanly in-place without rebuilding whole table
                self._rows = self.service.list_exclusive_area_rows()
                self._row_by_key = {(r.instance_name, r.ea_name): r for r in self._rows}
                new_row = self._row_by_key.get((i, e))
                r_pos = self._find_table_row_by_key(i, e)
                if new_row is not None and r_pos is not None:
                    self._reloading = True
                    try:
                        same_target_domain = (
                            prev_row is not None
                            and (prev_row.mechanism in ("OS_RESOURCE", "OS_SPINLOCK") or new_row.mechanism in ("OS_RESOURCE", "OS_SPINLOCK"))
                            and prev_row.mechanism == new_row.mechanism
                        )
                        self._apply_row_visuals(
                            r_pos,
                            new_row,
                            mc,
                            tc,
                            gc,
                            rebuild_target=not same_target_domain,
                        )
                        self._refresh_summary_label()
                    finally:
                        self._reloading = False
                self.config_changed.emit()

            mech_combo.currentIndexChanged.connect(_commit)
            target_combo.currentIndexChanged.connect(_commit)
            gen_chk.stateChanged.connect(_commit)

        self.table.verticalScrollBar().setValue(scroll_val)

    def _configure_target_combo(
        self,
        combo: QComboBox,
        mechanism: str,
        os_resource: Optional[str],
        os_spinlock: Optional[str],
    ) -> None:
        combo.clear()
        if mechanism == "OS_RESOURCE":
            combo.setEnabled(True)
            combo.addItem("(请选择 OsResource)", "")
            names = list(getattr(self, "_os_resources", []))
            if os_resource and os_resource not in names:
                names.append(os_resource)
            for n in names:
                combo.addItem(n, n)
            idx = combo.findData(os_resource or "")
            combo.setCurrentIndex(max(0, idx))
        elif mechanism == "OS_SPINLOCK":
            combo.setEnabled(True)
            combo.addItem("(请选择 OsSpinlock)", "")
            names = list(getattr(self, "_os_spinlocks", []))
            if os_spinlock and os_spinlock not in names:
                names.append(os_spinlock)
            for n in names:
                combo.addItem(n, n)
            idx = combo.findData(os_spinlock or "")
            combo.setCurrentIndex(max(0, idx))
        else:
            combo.setEnabled(False)
            combo.addItem("-", "")

    def _on_sync_missing(self) -> None:
        from PySide6.QtWidgets import QDialog

        from .auto_fix_confirm_dialog import AutoFixConfirmDialog, AutoFixItem

        preview_lines = self.service.preview_solving_action("sync_missing_ea")
        item = AutoFixItem(
            item_id="rte:sync_missing_ea_tab",
            title="同步缺失临界区",
            severity="warning",
            code="BSW_EA_MISSING",
            module_name="Rte",
            location="/Rte",
            cause="BSW InternalBehavior 中声明了 ExclusiveArea，但 Rte ECUC 尚未配置对应的 RteBswExclusiveAreaImpl。",
            plan="预期具体变更：\n" + "\n".join(preview_lines),
            risk_note="仅修改工作台内存中的 Rte 配置，受 Pre-Compile 锁保护的条目将被跳过；点「取消」或「恢复」可回滚，点「确定」后支持 Ctrl+Z 撤销。",
        )
        dialog = AutoFixConfirmDialog([item], batch=False, parent=self)
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return

        count, locked = self.service._sync_missing_exclusive_areas_detailed()
        self.reload()
        if count > 0:
            self.config_changed.emit()
        if count:
            msg = f"已创建 {count} 条缺失的 RteBswExclusiveAreaImpl 配置。"
        elif locked:
            msg = "未创建新配置（部分项受基线 Pre 锁保护已跳过）。"
        else:
            msg = "所有 IB 临界区均已同步到 Rte ECUC。"
        if locked and count:
            msg += f"\n跳过受 Pre 锁保护的项：{len(locked)} 处。"
        QMessageBox.information(self, "同步临界区", msg)

    def _on_batch_apply(self) -> None:
        selected_rows = sorted({idx.row() for idx in self.table.selectedIndexes()})
        if not selected_rows:
            QMessageBox.information(self, "批量设置", "请先在表格中选择至少一行临界区。")
            return
        targets: List[Tuple[str, str]] = []
        for r_idx in selected_rows:
            item = self.table.item(r_idx, 0)
            if item is None:
                continue
            inst_name, ea_name, _ = item.data(Qt.UserRole)
            targets.append((inst_name, ea_name))
        if not targets:
            return
        mech = self.batch_mech_combo.currentData() or self.batch_mech_combo.currentText()
        tgt = self.batch_target_combo.currentData() or None
        updated = self.service.batch_set_mechanism(
            targets,
            mech,
            os_resource=tgt if mech == "OS_RESOURCE" else None,
            os_spinlock=tgt if mech == "OS_SPINLOCK" else None,
        )
        self.reload()
        if updated > 0:
            self.config_changed.emit()
        if updated < len(targets):
            QMessageBox.warning(
                self,
                "部分项受 Pre 锁保护",
                f"已更新 {updated}/{len(targets)} 项；其余项受基线 Pre 锁保护未修改。",
            )


class TaskMappingTab(QWidget):
    """Tab 3: BSW Event-to-Task mapping & in-task ordering (with read-only SWC context)."""

    config_changed = Signal()

    def __init__(self, service: RteWorkbenchService, parent=None) -> None:
        super().__init__(parent)
        self.service = service
        self._reloading = False
        self._mapped_by_task: Dict[str, List[TaskEventMappingRow]] = {}
        self._unmapped: List[TaskEventMappingRow] = []
        self._recommended_task: Optional[str] = None
        self._task_base_labels: Dict[str, str] = {}
        self._activations: List[OsActivationInfo] = []
        self._os_loaded: bool = False

        outer = QVBoxLayout(self)

        top = QHBoxLayout()
        self.filter_edit = QLineEdit()
        self.filter_edit.setPlaceholderText("过滤 Task / 模块 / 事件 / MainFunction...")
        self.filter_edit.textChanged.connect(self._apply_filter_display)
        top.addWidget(self.filter_edit, 1)

        self.include_swc_check = QCheckBox("显示 SWC 映射（只读上下文）")
        self.include_swc_check.setChecked(True)
        self.include_swc_check.stateChanged.connect(lambda: self.reload())
        top.addWidget(self.include_swc_check)

        self.edit_swc_check = QCheckBox("编辑 SWC 事件映射")
        self.edit_swc_check.setChecked(False)
        self.edit_swc_check.setToolTip("勾选后可在左侧 Task 树和右侧待映射表中对 SWC 事件执行映射、排序和取消映射")
        self.edit_swc_check.stateChanged.connect(self._on_edit_swc_toggled)
        top.addWidget(self.edit_swc_check)

        self.summary_label = QLabel("")
        self.summary_label.setStyleSheet("color: gray;")
        top.addWidget(self.summary_label)
        outer.addLayout(top)

        splitter = QSplitter(Qt.Horizontal)

        # Left pane: OsTask tree
        left = QWidget()
        left_layout = QVBoxLayout(left)
        left_layout.setContentsMargins(0, 0, 0, 0)
        left_layout.addWidget(QLabel("已映射调度顺序（按 OsTask 分组）"))

        self.mapped_tree = QTreeWidget()
        self.mapped_tree.setHeaderLabels([
            "Task / 事件",
            "模块",
            "实体 / MainFunction",
            "序号",
            "周期",
            "来源",
        ])
        self.mapped_tree.setColumnWidth(0, 235)
        self.mapped_tree.setColumnWidth(1, 90)
        self.mapped_tree.setColumnWidth(2, 185)
        self.mapped_tree.setColumnWidth(3, 55)
        self.mapped_tree.setColumnWidth(4, 70)
        self.mapped_tree.setColumnWidth(5, 85)
        self.mapped_tree.currentItemChanged.connect(self._on_tree_selection_changed)
        left_layout.addWidget(self.mapped_tree, 1)

        left_btns = QHBoxLayout()
        self.move_up_btn = QPushButton("上移")
        self.move_up_btn.clicked.connect(lambda: self._on_move(-1))
        self.move_down_btn = QPushButton("下移")
        self.move_down_btn.clicked.connect(lambda: self._on_move(1))
        self.set_pos_btn = QPushButton("修改序号...")
        self.set_pos_btn.clicked.connect(self._on_set_position)
        self.unmap_btn = QPushButton("取消映射")
        self.unmap_btn.clicked.connect(self._on_unmap)
        for btn in (self.move_up_btn, self.move_down_btn, self.set_pos_btn, self.unmap_btn):
            btn.setEnabled(False)
            left_btns.addWidget(btn)
        left_btns.addStretch()
        left_layout.addLayout(left_btns)
        splitter.addWidget(left)

        # Right pane: Unmapped BSW events
        right = QWidget()
        right_layout = QVBoxLayout(right)
        right_layout.setContentsMargins(0, 0, 0, 0)
        right_layout.addWidget(QLabel("未映射 BSW 调度事件"))

        self.unmapped_table = QTableWidget(0, 5)
        self.unmapped_table.setHorizontalHeaderLabels([
            "模块",
            "事件",
            "实体 / MainFunction",
            "周期",
            "来源",
        ])
        self.unmapped_table.verticalHeader().setVisible(False)
        self.unmapped_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.unmapped_table.setSelectionMode(QAbstractItemView.ExtendedSelection)
        self.unmapped_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        u_header = self.unmapped_table.horizontalHeader()
        u_header.setSectionResizeMode(QHeaderView.Interactive)
        for col, width in enumerate((90, 190, 190, 65, 110)):
            self.unmapped_table.setColumnWidth(col, width)
        self.unmapped_table.itemSelectionChanged.connect(self._update_map_button_state)
        self.unmapped_table.doubleClicked.connect(self._on_map_selected)
        right_layout.addWidget(self.unmapped_table, 1)

        assign_bar = QHBoxLayout()
        assign_bar.addWidget(QLabel("目标 OsTask："))
        self.target_task_combo = QComboBox()
        self.target_task_combo.currentIndexChanged.connect(self._update_map_button_state)
        assign_bar.addWidget(self.target_task_combo, 1)
        self.map_btn = QPushButton("映射到选中 Task")
        self.map_btn.setEnabled(False)
        self.map_btn.clicked.connect(self._on_map_selected)
        assign_bar.addWidget(self.map_btn)
        right_layout.addLayout(assign_bar)

        rec_bar = QHBoxLayout()
        self.period_hint_label = QLabel("请选择一个或多个未映射 BSW 事件（支持 Ctrl/Shift 多选）")
        self.period_hint_label.setStyleSheet("color: gray;")
        rec_bar.addWidget(self.period_hint_label, 1)
        self.apply_rec_task_btn = QPushButton("切换到推荐 Task")
        self.apply_rec_task_btn.hide()
        self.apply_rec_task_btn.clicked.connect(self._on_apply_recommended_task)
        rec_bar.addWidget(self.apply_rec_task_btn)
        right_layout.addLayout(rec_bar)

        splitter.addWidget(right)
        splitter.setSizes([660, 480])
        outer.addWidget(splitter, 1)

        self.reload()

    def reload(self) -> None:
        self._reloading = True
        try:
            include_swc = self.include_swc_check.isChecked()
            self._tasks = self.service.list_os_tasks()
            self._activations = self.service.list_os_activations()
            self._os_loaded = self.service.has_os_module()
            include_unmapped_swc = bool(getattr(self, "edit_swc_check", None) and self.edit_swc_check.isChecked())
            self._mapped_by_task, self._unmapped = self.service.list_task_mappings(
                include_swc=include_swc or include_unmapped_swc,
                include_unmapped_swc=include_unmapped_swc,
            )

            prev_task = self.target_task_combo.currentData()
            self.target_task_combo.clear()
            self._task_base_labels.clear()
            for t in self._tasks:
                label = f"{t.name} (prio={t.priority})" if t.priority is not None else t.name
                if t.missing_in_os:
                    label = f"{t.name} [Os中未定义]"
                self._task_base_labels[t.name] = label
                self.target_task_combo.addItem(label, t.name)
            if prev_task:
                idx = self.target_task_combo.findData(prev_task)
                if idx >= 0:
                    self.target_task_combo.setCurrentIndex(idx)

            self._populate_views()
        finally:
            self._reloading = False
        self._update_tree_buttons()
        self._update_map_button_state()

    def _apply_filter_display(self) -> None:
        if self._reloading:
            return
        self._reloading = True
        try:
            self._populate_views()
        finally:
            self._reloading = False
        self._update_tree_buttons()
        self._update_map_button_state()

    def _populate_views(self) -> None:
        query = self.filter_edit.text().strip().lower()
        selected_key = self._selected_mapping_key()

        self.mapped_tree.clear()
        total_mapped = 0
        item_to_select: Optional[QTreeWidgetItem] = None
        acts_by_task: Dict[str, List[OsActivationInfo]] = {}
        for act in getattr(self, "_activations", []):
            if act.alarm_name or act.schedule_table_name:
                target_tasks = act.resolved_task_names or ((act.task_name,) if act.task_name else ())
                for tname in target_tasks:
                    acts_by_task.setdefault(tname, []).append(act)

        for task_info in self._tasks:
            task_rows = self._mapped_by_task.get(task_info.name, [])
            total_mapped += len(task_rows)
            task_matches = not query or query in task_info.name.lower()
            matching_children = [
                r
                for r in task_rows
                if task_matches
                or query in r.event_name.lower()
                or query in r.module_name.lower()
                or (r.entity_name and query in r.entity_name.lower())
            ]
            if query and not matching_children and not task_matches:
                continue

            desc_parts = []
            if task_info.priority is not None:
                desc_parts.append(f"prio={task_info.priority}")
            if task_info.task_type:
                desc_parts.append(task_info.task_type)
            if task_info.missing_in_os:
                desc_parts.append("Os未定义")
            desc_parts.append(f"{len(task_rows)} 项")

            bsw_periods: List[float] = []
            seen_p: set = set()
            for r in task_rows:
                if r.is_swc or r.period_sec is None:
                    continue
                rp = round(float(r.period_sec), 9)
                if rp not in seen_p:
                    seen_p.add(rp)
                    bsw_periods.append(rp)
            bsw_periods.sort()
            if len(bsw_periods) == 1:
                task_period_text = _format_period(bsw_periods[0])
            elif len(bsw_periods) > 1:
                task_period_text = "混合: " + "/".join(_format_period(p) for p in bsw_periods)
            else:
                task_period_text = ""

            task_acts = acts_by_task.get(task_info.name, [])
            periodic_bsw = [
                r
                for r in task_rows
                if (not r.is_swc) and r.period_sec is not None and r.period_sec > 0
            ]
            task_source_text = ""
            task_source_tooltip = ""
            if task_acts:
                has_alarm = any(a.alarm_name for a in task_acts)
                has_schtbl = any(a.schedule_table_name for a in task_acts)
                if has_alarm and has_schtbl:
                    task_source_text = "Alarm+SchTbl"
                elif has_schtbl:
                    task_source_text = "SchTbl"
                else:
                    task_source_text = "Alarm"
                act_details = [
                    f"{a.name}: {a.schedule_table_name or a.alarm_name}"
                    + (f" ({_format_period(a.expected_tick_duration)})" if a.expected_tick_duration else "")
                    + (f" +{a.expected_offset * 1000:g} ms" if a.expected_offset else "")
                    for a in task_acts
                ]
                tick_hint = next(
                    (f" ({_format_period(a.expected_tick_duration)})" for a in task_acts if a.expected_tick_duration),
                    "",
                )
                task_source_text = f"{task_source_text}{tick_hint}"
                task_source_tooltip = "RteOsInteraction 激活源：\n" + "\n".join(act_details)
            elif getattr(self, "_os_loaded", False) and (not task_info.missing_in_os) and periodic_bsw:
                if not all(r.used_os_alarm or r.used_os_schtbl_ep for r in periodic_bsw):
                    if getattr(task_info, "is_init", False):
                        task_source_text = "⚠️ Init任务挂定时"
                        task_source_tooltip = (
                            f"'{task_info.name}' 是初始化/自启动任务（仅启动时运行一次），"
                            "请将定时事件迁移至对应周期 OsTask（不要配置周期 Alarm）"
                        )
                    else:
                        task_source_text = "⚠️ 缺激活源"
                        task_source_tooltip = (
                            "该周期任务未在 RteOsInteraction/RteUsedOsActivation 中关联 "
                            "OsAlarm 或 OsScheduleTable（面向阶段 3）"
                        )

            parent_item = QTreeWidgetItem([
                task_info.name,
                "",
                ", ".join(desc_parts),
                "",
                task_period_text,
                task_source_text,
            ])
            parent_item.setData(0, Qt.UserRole, ("task", task_info.name))
            if task_info.missing_in_os:
                parent_item.setForeground(0, _WARN_COLOR)
            if len(bsw_periods) > 1:
                parent_item.setForeground(4, _WARN_COLOR)
                parent_item.setToolTip(
                    4,
                    "该 OsTask 下同时挂载了不同周期的 BSW 定时事件，请确认调度分频或拆分到独立 Task",
                )
            if task_source_text in ("⚠️ 缺激活源", "⚠️ Init任务挂定时"):
                parent_item.setForeground(5, _WARN_COLOR)
            if task_source_tooltip:
                parent_item.setToolTip(5, task_source_tooltip)

            for r in matching_children if query else task_rows:
                edit_swc = bool(getattr(self, "edit_swc_check", None) and self.edit_swc_check.isChecked())
                badge = _event_kind_badge(r.event_kind)
                ev_suffix = f" · {r.used_os_event}" if r.used_os_event else ""
                if r.is_swc:
                    mode_lbl = "(可编辑)" if edit_swc else "(只读)"
                    src_col = f"SWC {badge}{ev_suffix} {mode_lbl}".strip()
                    src_tip = f"{r.event_kind or ''}" + (f"\nOsEvent: {r.used_os_event}" if r.used_os_event else "")
                elif task_info.task_type == "EXTENDED" and not r.used_os_event:
                    src_col = f"BSW {badge} ⚠️缺OsEvent".strip()
                    src_tip = "目标任务为 EXTENDED 类型，缺少 RteBswUsedOsEventRef"
                else:
                    src_col = f"BSW {badge}{ev_suffix}".strip()
                    src_tip = f"{r.event_kind or ''}" + (f"\nOsEvent: {r.used_os_event}" if r.used_os_event else "")

                child = QTreeWidgetItem([
                    r.event_name,
                    r.module_name,
                    r.entity_name or "-",
                    "-" if r.position is None else str(r.position),
                    _format_period(r.period_sec),
                    src_col,
                ])
                child.setData(0, Qt.UserRole, ("mapping", r))
                if r.is_swc and not edit_swc:
                    for col in range(6):
                        child.setForeground(col, _MUTED_COLOR)
                elif "⚠️缺OsEvent" in src_col:
                    child.setForeground(5, _WARN_COLOR)
                if src_tip:
                    child.setToolTip(5, src_tip)
                parent_item.addChild(child)
                if selected_key is not None and (not r.is_swc or edit_swc) and (r.instance_name, r.mapping_name) == selected_key:
                    item_to_select = child

            self.mapped_tree.addTopLevelItem(parent_item)
            if matching_children or task_rows:
                parent_item.setExpanded(True)

        if item_to_select is not None:
            self.mapped_tree.setCurrentItem(item_to_select)

        # Unmapped BSW/SWC table
        filtered_unmapped = [
            r
            for r in self._unmapped
            if not query
            or query in r.module_name.lower()
            or query in r.event_name.lower()
            or (r.entity_name and query in r.entity_name.lower())
        ]
        self.unmapped_table.setRowCount(len(filtered_unmapped))
        for r_idx, row in enumerate(filtered_unmapped):
            mod_item = QTableWidgetItem(row.module_name)
            mod_item.setData(Qt.UserRole, row)
            self.unmapped_table.setItem(r_idx, 0, mod_item)
            self.unmapped_table.setItem(r_idx, 1, QTableWidgetItem(row.event_name))
            self.unmapped_table.setItem(r_idx, 2, QTableWidgetItem(row.entity_name or "-"))
            self.unmapped_table.setItem(r_idx, 3, QTableWidgetItem(_format_period(row.period_sec)))
            badge = _event_kind_badge(row.event_kind)
            base_src = "ECUC (未映射)" if row.has_ecuc_container else "仅 IB"
            src_item = QTableWidgetItem(f"{badge} {base_src}".strip())
            if not row.has_ecuc_container:
                src_item.setForeground(_WARN_COLOR)
            self.unmapped_table.setItem(r_idx, 4, src_item)

        self.summary_label.setText(
            f"OsTask {len(self._tasks)} 个 | 已映射事件 {total_mapped} | 未映射 BSW 事件 {len(self._unmapped)}"
        )

    def _on_edit_swc_toggled(self) -> None:
        if self.edit_swc_check.isChecked() and not self.include_swc_check.isChecked():
            self.include_swc_check.blockSignals(True)
            self.include_swc_check.setChecked(True)
            self.include_swc_check.blockSignals(False)
        self.reload()

    def _selected_mapping_key(self) -> Optional[Tuple[str, str]]:
        item = self.mapped_tree.currentItem()
        if item is None:
            return None
        payload = item.data(0, Qt.UserRole)
        if not payload or payload[0] != "mapping":
            return None
        row: TaskEventMappingRow = payload[1]
        edit_swc = bool(getattr(self, "edit_swc_check", None) and self.edit_swc_check.isChecked())
        if row.is_swc and not edit_swc:
            return None
        return (row.instance_name, row.mapping_name)

    def _selected_bsw_mapping(self) -> Optional[TaskEventMappingRow]:
        item = self.mapped_tree.currentItem()
        if item is None:
            return None
        payload = item.data(0, Qt.UserRole)
        if not payload or payload[0] != "mapping":
            return None
        row: TaskEventMappingRow = payload[1]
        edit_swc = bool(getattr(self, "edit_swc_check", None) and self.edit_swc_check.isChecked())
        return None if (row.is_swc and not edit_swc) else row

    def _on_tree_selection_changed(self, current: Optional[QTreeWidgetItem], _prev) -> None:
        if current is not None:
            payload = current.data(0, Qt.UserRole)
            target_task: Optional[str] = None
            if payload and payload[0] == "task":
                target_task = payload[1]
            elif payload and payload[0] == "mapping":
                target_task = payload[1].task_name
            if target_task:
                idx = self.target_task_combo.findData(target_task)
                if idx >= 0:
                    self.target_task_combo.setCurrentIndex(idx)
        self._update_tree_buttons()

    def _update_tree_buttons(self) -> None:
        row = self._selected_bsw_mapping()
        is_bsw = row is not None
        self.move_up_btn.setEnabled(is_bsw)
        self.move_down_btn.setEnabled(is_bsw)
        self.set_pos_btn.setEnabled(is_bsw)
        self.unmap_btn.setEnabled(is_bsw)

    def _selected_unmapped_rows(self) -> List[TaskEventMappingRow]:
        selected_rows = sorted({idx.row() for idx in self.unmapped_table.selectedIndexes()})
        rows: List[TaskEventMappingRow] = []
        for r_idx in selected_rows:
            item = self.unmapped_table.item(r_idx, 0)
            if item is not None:
                ev_row = item.data(Qt.UserRole)
                if ev_row is not None:
                    rows.append(ev_row)
        return rows

    def _update_map_button_state(self) -> None:
        if self._reloading:
            return
        selected = self._selected_unmapped_rows()
        cur_task = self.target_task_combo.currentData()
        self.map_btn.setEnabled(bool(selected) and bool(cur_task))
        self.map_btn.setText(
            f"批量映射到选中 Task ({len(selected)} 项)"
            if len(selected) > 1
            else "映射到选中 Task"
        )

        rec_task, reason = self.service.recommend_task_for_events(
            selected,
            getattr(self, "_tasks", []),
            self._mapped_by_task,
        )
        self._recommended_task = rec_task

        for i in range(self.target_task_combo.count()):
            name = self.target_task_combo.itemData(i)
            base = self._task_base_labels.get(name, name or "")
            self.target_task_combo.setItemText(
                i, f"{base} ★ 推荐" if (rec_task and name == rec_task) else base
            )

        if rec_task and cur_task and rec_task != cur_task:
            self.apply_rec_task_btn.setText(f"切换到推荐: {rec_task}")
            self.apply_rec_task_btn.show()
            self.period_hint_label.setStyleSheet("color: #a65e00;")
            self.period_hint_label.setText(f"{reason}（当前目标：{cur_task}）")
        else:
            self.apply_rec_task_btn.hide()
            if rec_task and rec_task == cur_task:
                self.period_hint_label.setStyleSheet("color: #1b7f37;")
            elif "多种周期" in reason or "未匹配" in reason:
                self.period_hint_label.setStyleSheet("color: #a65e00;")
            else:
                self.period_hint_label.setStyleSheet("color: gray;")
            self.period_hint_label.setText(reason)

    def _on_apply_recommended_task(self) -> None:
        if not self._recommended_task:
            return
        idx = self.target_task_combo.findData(self._recommended_task)
        if idx >= 0:
            self.target_task_combo.setCurrentIndex(idx)

    def _on_map_selected(self) -> None:
        selected = self._selected_unmapped_rows()
        task_name = self.target_task_combo.currentData()
        if not selected or not task_name:
            return
        bsw_rows = [r for r in selected if not r.is_swc]
        swc_rows = [r for r in selected if r.is_swc]
        mapped_cnt = 0
        skipped_locked: List[str] = []
        if bsw_rows:
            c, skipped = self.service.batch_map_events_to_task(bsw_rows, task_name)
            mapped_cnt += c
            skipped_locked.extend(skipped)
        for swc_r in swc_rows:
            try:
                self.service.map_swc_event_to_task(
                    swc_r.instance_name,
                    swc_r.event_name,
                    task_name,
                    event_ref=swc_r.event_ref,
                    event_kind=swc_r.event_kind,
                )
                mapped_cnt += 1
            except PreLockedError as exc:
                skipped_locked.append(str(exc))
        if mapped_cnt > 0 or skipped_locked:
            self.reload()
        if mapped_cnt > 0:
            self.config_changed.emit()
        if skipped_locked:
            QMessageBox.warning(
                self,
                "受基线 Pre 锁保护",
                f"已映射 {mapped_cnt}/{len(selected)} 项；其余 {len(skipped_locked)} 项受基线 Pre 锁保护未修改。",
            )

    def _on_move(self, delta: int) -> None:
        row = self._selected_bsw_mapping()
        if row is None or not row.task_name:
            return
        try:
            if row.is_swc:
                moved = self.service.move_swc_event_in_task(
                    row.task_name, row.instance_name, row.mapping_name, delta
                )
            else:
                moved = self.service.move_event_in_task(
                    row.task_name, row.instance_name, row.mapping_name, delta
                )
        except PreLockedError as exc:
            QMessageBox.warning(self, "受基线 Pre 锁保护", f"无法调整调度顺序：\n{exc}")
            self.reload()
            return
        if moved:
            self.reload()
            self.config_changed.emit()

    def _on_set_position(self) -> None:
        row = self._selected_bsw_mapping()
        if row is None:
            return
        cur_pos = row.position if row.position is not None else 0
        new_pos, ok = QInputDialog.getInt(
            self,
            "设置调度序号",
            f"为 {row.module_name}.{row.event_name} 设置调度序号：",
            cur_pos,
            0,
            99999,
        )
        if not ok:
            return
        try:
            if row.is_swc and row.task_name:
                self.service.map_swc_event_to_task(
                    row.instance_name,
                    row.mapping_name,
                    row.task_name,
                    event_ref=row.event_ref,
                    event_kind=row.event_kind,
                    position=new_pos,
                )
                changed = True
            else:
                changed = self.service.set_event_position(row.instance_name, row.mapping_name, new_pos)
        except PreLockedError as exc:
            QMessageBox.warning(self, "受基线 Pre 锁保护", f"无法修改调度序号：\n{exc}")
            self.reload()
            return
        if changed:
            self.reload()
            self.config_changed.emit()

    def _on_unmap(self) -> None:
        row = self._selected_bsw_mapping()
        if row is None:
            return
        try:
            if row.is_swc:
                changed = self.service.unmap_swc_event(row.instance_name, row.mapping_name)
            else:
                changed = self.service.unmap_event(row.instance_name, row.mapping_name)
        except PreLockedError as exc:
            QMessageBox.warning(self, "受基线 Pre 锁保护", f"无法取消映射：\n{exc}")
            self.reload()
            return
        if changed:
            self.reload()
            self.config_changed.emit()


class BswBehaviorTab(QWidget):
    """View 2 (index 1): BSW / SchM Master-Detail (BSW Instances | Schedulable Entities + EA Matrix)."""

    config_changed = Signal()

    def __init__(self, service: RteWorkbenchService, parent=None) -> None:
        super().__init__(parent)
        self.service = service
        self._syncing = False

        outer = QVBoxLayout(self)
        splitter = QSplitter(Qt.Horizontal)

        # Left pane: BSW instances & sync
        left_box = QGroupBox("BSW 模块实例清单与同步")
        ll = QVBoxLayout(left_box)
        self.instances_tab = BswInstancesTab(service, self)
        ll.addWidget(self.instances_tab, 1)
        splitter.addWidget(left_box)

        # Right pane: vertical split of Schedulable Entities + ExclusiveArea matrix
        right_split = QSplitter(Qt.Vertical)

        ent_box = QGroupBox("BSW 可调度实体 (Schedulable Entities / MainFunctions)")
        el = QVBoxLayout(ent_box)
        ent_hdr = QHBoxLayout()
        self.selected_bsw_label = QLabel("全部 BSW 模块（选中左侧模块可过滤实体与临界区）")
        self.selected_bsw_label.setStyleSheet("color: #57606a;")
        ent_hdr.addWidget(self.selected_bsw_label, 1)
        self.show_all_ea_btn = QPushButton("显示全部模块")
        self.show_all_ea_btn.clicked.connect(self.show_all_modules)
        ent_hdr.addWidget(self.show_all_ea_btn)
        el.addLayout(ent_hdr)

        self.entities_table = QTableWidget(0, 6)
        self.entities_table.setHorizontalHeaderLabels([
            "模块",
            "可调度实体",
            "关联事件",
            "事件类型",
            "周期",
            "OsTask (序号)",
        ])
        self.entities_table.verticalHeader().setVisible(False)
        self.entities_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.entities_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.entities_table.setAlternatingRowColors(True)
        ehdr = self.entities_table.horizontalHeader()
        ehdr.setSectionResizeMode(QHeaderView.Interactive)
        ehdr.setSectionResizeMode(2, QHeaderView.Stretch)
        el.addWidget(self.entities_table, 1)
        right_split.addWidget(ent_box)

        ea_box = QGroupBox("SchM 临界区保护矩阵 (ExclusiveArea)")
        eal = QVBoxLayout(ea_box)
        self.ea_tab = ExclusiveAreasTab(service, self)
        eal.addWidget(self.ea_tab, 1)
        right_split.addWidget(ea_box)

        right_split.setSizes([240, 420])
        splitter.addWidget(right_split)
        splitter.setSizes([450, 700])
        outer.addWidget(splitter, 1)

        self.instances_tab.table.itemSelectionChanged.connect(self._on_bsw_row_selected)
        self.instances_tab.config_changed.connect(self._on_instances_changed)
        self.ea_tab.config_changed.connect(self._on_ea_changed)
        self._refresh_entities(None)

    def reload(self) -> None:
        self._syncing = True
        try:
            selected = self.instances_tab._selected_row()
            sel_mod = selected.module_name if selected is not None else None
            self.instances_tab.reload()
            self.ea_tab.reload()
            if sel_mod:
                for idx, row in enumerate(self.instances_tab._rows):
                    if row.module_name == sel_mod:
                        self.instances_tab.table.selectRow(idx)
                        break
            self._refresh_entities(sel_mod)
        finally:
            self._syncing = False

    def show_all_modules(self) -> None:
        self._syncing = True
        try:
            self.instances_tab.table.clearSelection()
            self.ea_tab.module_filter.setCurrentIndex(0)
            self._refresh_entities(None)
        finally:
            self._syncing = False

    def _refresh_entities(self, module_name: Optional[str]) -> None:
        rows: List[BswSchedulableEntityRow] = []
        if module_name:
            rows = self.service.list_bsw_schedulable_entities(module_name)
            self.selected_bsw_label.setText(f"当前模块：{module_name}（可调度实体 {len(rows)} 项）")
        else:
            seen_mods: List[str] = [
                r.module_name for r in self.instances_tab._rows if r.status in ("active", "unregistered")
            ]
            for mod in seen_mods:
                rows.extend(self.service.list_bsw_schedulable_entities(mod))
            self.selected_bsw_label.setText(f"全部 BSW 模块（可调度实体 {len(rows)} 项；点击左侧行可过滤）")

        self.entities_table.setRowCount(len(rows))
        for idx, ent in enumerate(rows):
            task_desc = (
                f"{ent.task_name} (#{ent.position if ent.position is not None else '-'})"
                if ent.task_name
                else "未映射"
            )
            badge = _event_kind_badge(ent.event_kind)
            vals = [
                ent.module_name,
                ent.symbol,
                ent.event_name,
                badge or ent.event_kind,
                _format_period(ent.period_sec),
                task_desc,
            ]
            for c_idx, txt in enumerate(vals):
                it = QTableWidgetItem(txt)
                if c_idx == 5 and not ent.task_name:
                    it.setForeground(_WARN_COLOR)
                self.entities_table.setItem(idx, c_idx, it)

    def _on_bsw_row_selected(self) -> None:
        if self._syncing:
            return
        row = self.instances_tab._selected_row()
        mod = row.module_name if row is not None else None
        self._refresh_entities(mod)
        if mod:
            idx = self.ea_tab.module_filter.findData(mod)
            if idx >= 0:
                self.ea_tab.module_filter.setCurrentIndex(idx)

    def _on_instances_changed(self) -> None:
        if self._syncing:
            return
        self._syncing = True
        try:
            self.ea_tab.reload()
            row = self.instances_tab._selected_row()
            self._refresh_entities(row.module_name if row is not None else None)
        finally:
            self._syncing = False
        self.config_changed.emit()

    def _on_ea_changed(self) -> None:
        if self._syncing:
            return
        self._syncing = True
        try:
            row = self.instances_tab._selected_row()
            sel_mod = row.module_name if row is not None else None
            self.instances_tab.reload()
            if sel_mod:
                for idx, r in enumerate(self.instances_tab._rows):
                    if r.module_name == sel_mod:
                        self.instances_tab.table.selectRow(idx)
                        break
            self._refresh_entities(sel_mod)
        finally:
            self._syncing = False
        self.config_changed.emit()
