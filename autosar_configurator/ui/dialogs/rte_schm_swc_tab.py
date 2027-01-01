"""View 1 of RteSchmWorkbench: SWC-centric Master-Detail Editor (ECU Software Components)."""

from typing import List, Optional

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QColor
from PySide6.QtWidgets import (
    QAbstractItemView,
    QComboBox,
    QGroupBox,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QSplitter,
    QTabWidget,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from ...core.config_manager import PreLockedError
from ...generator.rte.workbench_service import (
    RteWorkbenchService,
    SwcComponentDetail,
    SwcExclusiveAreaRow,
    SwcInstanceSummaryRow,
    SwcPortDetailRow,
    SwcServiceDetailRow,
)
from .rte_schm_tabs import EA_MECHANISM_DISPLAY, _populate_mechanism_combo

_OK_COLOR = QColor("#1b7f37")
_WARN_COLOR = QColor("#a65e00")
_ERR_COLOR = QColor("#b00020")
_INFO_COLOR = QColor("#1f5fbf")
_MUTED_COLOR = QColor("#6e7781")

_EV_BADGES = {
    "TIMING-EVENT": "[Timing]",
    "INIT-EVENT": "[Init]",
    "DATA-RECEIVED-EVENT": "[DRE]",
    "SWC-MODE-SWITCH-EVENT": "[ModeSw]",
    "OPERATION-INVOKED-EVENT": "[OIE]",
}


def _ro_item(text: str, *, color: Optional[QColor] = None, bold: bool = False) -> QTableWidgetItem:
    it = QTableWidgetItem(text)
    it.setFlags(it.flags() & ~Qt.ItemIsEditable)
    if color is not None:
        it.setForeground(color)
    if bold:
        f = it.font()
        f.setBold(True)
        it.setFont(f)
    return it


class SwcComponentsTab(QWidget):
    """View 1 (index 0): SWC Master list + 5 contextual detail sub-tabs."""

    config_changed = Signal()

    def __init__(self, service: RteWorkbenchService, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self.service = service
        self._reloading = False
        self._swc_rows: List[SwcInstanceSummaryRow] = []
        self._visible_swcs: List[SwcInstanceSummaryRow] = []
        self._current_detail: Optional[SwcComponentDetail] = None
        self._selected_instance_name: Optional[str] = None

        outer = QVBoxLayout(self)

        # Top search + Composition discovery bar
        top = QHBoxLayout()
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("搜索 SWC 原型、类型、OsApplication 或 Core...")
        self.search_edit.textChanged.connect(self._apply_swc_filter)
        top.addWidget(self.search_edit, 1)

        self.discover_btn = QPushButton("从 Composition 自动发现并登记 SWC")
        self.discover_btn.setToolTip("扫描 System Description Composition 中的未登记 SWC 原型并写入 RteSwComponentInstance")
        self.discover_btn.clicked.connect(self._on_discover_swcs)
        top.addWidget(self.discover_btn)

        self.summary_label = QLabel("")
        self.summary_label.setStyleSheet("color: #57606a;")
        top.addWidget(self.summary_label)
        outer.addLayout(top)

        splitter = QSplitter(Qt.Horizontal)

        # Left pane: SWC prototype list
        left = QWidget()
        ll = QVBoxLayout(left)
        ll.setContentsMargins(0, 0, 0, 0)
        ll.addWidget(QLabel("ECU 软件组件实例清单"))

        self.swc_table = QTableWidget(0, 4)
        self.swc_table.setHorizontalHeaderLabels(["SWC 原型", "OsApp / Core", "特性标记", "状态"])
        self.swc_table.verticalHeader().setVisible(False)
        self.swc_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.swc_table.setSelectionMode(QAbstractItemView.SingleSelection)
        self.swc_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.swc_table.setAlternatingRowColors(True)
        shdr = self.swc_table.horizontalHeader()
        shdr.setSectionResizeMode(QHeaderView.Interactive)
        shdr.setSectionResizeMode(1, QHeaderView.Stretch)
        for col, width in enumerate((155, 165, 95, 70)):
            self.swc_table.setColumnWidth(col, width)
        self.swc_table.itemSelectionChanged.connect(self._on_swc_selected)
        ll.addWidget(self.swc_table, 1)
        splitter.addWidget(left)

        # Right pane: Selected SWC detail header + 5 contextual sub-tabs
        right = QWidget()
        rl = QVBoxLayout(right)
        rl.setContentsMargins(0, 0, 0, 0)

        self.detail_header_label = QLabel("请选择左侧 SWC 原型查看详情")
        self.detail_header_label.setStyleSheet("font-weight: bold; color: #1f2328;")
        rl.addWidget(self.detail_header_label)

        self.detail_tabs = QTabWidget()

        # Sub-tab 0: Ports & Data Mapping
        ports_w = QWidget()
        pl = QVBoxLayout(ports_w)
        self.ports_table = QTableWidget(0, 9)
        self.ports_table.setHorizontalHeaderLabels([
            "端口",
            "方向",
            "接口",
            "数据元素",
            "C 类型",
            "ComSpec",
            "访问方式",
            "绑定目标",
            "状态",
        ])
        self.ports_table.verticalHeader().setVisible(False)
        self.ports_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.ports_table.setSelectionMode(QAbstractItemView.SingleSelection)
        self.ports_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.ports_table.setAlternatingRowColors(True)
        self.ports_table.horizontalHeader().setSectionResizeMode(QHeaderView.Interactive)
        self.ports_table.horizontalHeader().setSectionResizeMode(7, QHeaderView.Stretch)
        self.ports_table.itemSelectionChanged.connect(self._on_port_row_selected)
        pl.addWidget(self.ports_table, 1)

        p_edit = QGroupBox("选中 SR 端口 ComSignal 快速绑定")
        pe_l = QHBoxLayout(p_edit)
        self.port_sel_label = QLabel("未选中 SR 端口")
        self.port_sel_label.setMinimumWidth(180)
        pe_l.addWidget(self.port_sel_label)
        self.port_com_combo = QComboBox()
        self.port_com_combo.setMinimumWidth(260)
        pe_l.addWidget(self.port_com_combo, 1)
        self.port_bind_btn = QPushButton("绑定 ComSignal")
        self.port_bind_btn.setEnabled(False)
        self.port_bind_btn.clicked.connect(self._on_bind_port)
        pe_l.addWidget(self.port_bind_btn)
        self.port_unbind_btn = QPushButton("解除映射")
        self.port_unbind_btn.setEnabled(False)
        self.port_unbind_btn.clicked.connect(self._on_unbind_port)
        pe_l.addWidget(self.port_unbind_btn)
        pl.addWidget(p_edit)
        self.detail_tabs.addTab(ports_w, "Ports & Data Mapping")

        # Sub-tab 1: Service Mapping
        srv_w = QWidget()
        sl = QVBoxLayout(srv_w)
        self.services_table = QTableWidget(0, 8)
        self.services_table.setHorizontalHeaderLabels([
            "端口",
            "方向",
            "接口",
            "类别",
            "连接目标",
            "服务端 API",
            "PortArg 值",
            "状态",
        ])
        self.services_table.verticalHeader().setVisible(False)
        self.services_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.services_table.setSelectionMode(QAbstractItemView.SingleSelection)
        self.services_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.services_table.setAlternatingRowColors(True)
        self.services_table.horizontalHeader().setSectionResizeMode(QHeaderView.Interactive)
        self.services_table.horizontalHeader().setSectionResizeMode(4, QHeaderView.Stretch)
        self.services_table.itemSelectionChanged.connect(self._on_service_row_selected)
        sl.addWidget(self.services_table, 1)

        s_edit = QGroupBox("选中 R-Port 连接配置")
        se_l = QHBoxLayout(s_edit)
        self.srv_sel_label = QLabel("未选中服务/模式 R-Port")
        self.srv_sel_label.setMinimumWidth(180)
        se_l.addWidget(self.srv_sel_label)
        self.srv_provider_combo = QComboBox()
        self.srv_provider_combo.setMinimumWidth(260)
        se_l.addWidget(self.srv_provider_combo, 1)
        self.srv_connect_btn = QPushButton("建立连接")
        self.srv_connect_btn.setEnabled(False)
        self.srv_connect_btn.clicked.connect(self._on_connect_service)
        se_l.addWidget(self.srv_connect_btn)
        self.srv_disconnect_btn = QPushButton("断开连接")
        self.srv_disconnect_btn.setEnabled(False)
        self.srv_disconnect_btn.clicked.connect(self._on_disconnect_service)
        se_l.addWidget(self.srv_disconnect_btn)
        sl.addWidget(s_edit)
        self.detail_tabs.addTab(srv_w, "Service Mapping")

        # Sub-tab 2: Runnables & Events
        run_w = QWidget()
        rnl = QVBoxLayout(run_w)
        self.runnables_table = QTableWidget(0, 9)
        self.runnables_table.setHorizontalHeaderLabels([
            "Runnable",
            "C 入口符号",
            "触发事件",
            "事件类型",
            "触发条件/周期",
            "所属 OsTask",
            "序号",
            "OsEvent",
            "可并发",
        ])
        self.runnables_table.verticalHeader().setVisible(False)
        self.runnables_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.runnables_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.runnables_table.setAlternatingRowColors(True)
        self.runnables_table.horizontalHeader().setSectionResizeMode(QHeaderView.Interactive)
        self.runnables_table.horizontalHeader().setSectionResizeMode(4, QHeaderView.Stretch)
        rnl.addWidget(self.runnables_table, 1)
        self.detail_tabs.addTab(run_w, "Runnables & Events")

        # Sub-tab 3: Internal Data (PIM / IRV)
        int_w = QWidget()
        inl = QVBoxLayout(int_w)
        self.internal_data_empty_label = QLabel("当前 SWC 未声明 PIM 或 IRV 内部变量")
        self.internal_data_empty_label.setStyleSheet("color: #57606a; padding: 6px;")
        inl.addWidget(self.internal_data_empty_label)
        self.internal_data_table = QTableWidget(0, 6)
        self.internal_data_table.setHorizontalHeaderLabels([
            "类别",
            "变量名称",
            "C 类型",
            "初始值",
            "访问方式 / Runnable",
            "生成宏 / API 签名",
        ])
        self.internal_data_table.verticalHeader().setVisible(False)
        self.internal_data_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.internal_data_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.internal_data_table.setAlternatingRowColors(True)
        self.internal_data_table.horizontalHeader().setSectionResizeMode(QHeaderView.Interactive)
        self.internal_data_table.horizontalHeader().setSectionResizeMode(5, QHeaderView.Stretch)
        inl.addWidget(self.internal_data_table, 1)
        self.detail_tabs.addTab(int_w, "Internal Data (PIM / IRV)")

        # Sub-tab 4: ExclusiveAreas
        ea_w = QWidget()
        eal = QVBoxLayout(ea_w)
        self.ea_table = QTableWidget(0, 6)
        self.ea_table.setHorizontalHeaderLabels([
            "ExclusiveArea",
            "来源",
            "保护机制",
            "OsResource / OsSpinlock",
            "引用 Runnable",
            "状态",
        ])
        self.ea_table.verticalHeader().setVisible(False)
        self.ea_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.ea_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.ea_table.setAlternatingRowColors(True)
        self.ea_table.horizontalHeader().setSectionResizeMode(QHeaderView.Interactive)
        self.ea_table.horizontalHeader().setSectionResizeMode(4, QHeaderView.Stretch)
        eal.addWidget(self.ea_table, 1)
        self.detail_tabs.addTab(ea_w, "ExclusiveAreas")

        rl.addWidget(self.detail_tabs, 1)
        splitter.addWidget(right)
        splitter.setSizes([380, 760])
        outer.addWidget(splitter, 1)

        self.reload()

    def reload(self) -> None:
        self._reloading = True
        try:
            self._swc_rows = self.service.list_swc_instance_rows()
            unreg_cnt = len(self.service.discover_unregistered_swc_prototypes())
            self.discover_btn.setEnabled(unreg_cnt > 0)
            self.discover_btn.setText(
                f"从 Composition 自动发现并登记 SWC ({unreg_cnt})"
                if unreg_cnt > 0
                else "从 Composition 自动发现并登记 SWC"
            )
            self._apply_swc_filter()
        finally:
            self._reloading = False

    def select_instance(self, instance_name: str, sub_tab: Optional[int] = None) -> None:
        if sub_tab is not None and 0 <= sub_tab < self.detail_tabs.count():
            self.detail_tabs.setCurrentIndex(sub_tab)
        for idx, row in enumerate(self._visible_swcs):
            if row.instance_name == instance_name:
                self.swc_table.selectRow(idx)
                return

    def _apply_swc_filter(self) -> None:
        q = self.search_edit.text().strip().lower()
        prev_name = self._selected_instance_name

        filtered: List[SwcInstanceSummaryRow] = []
        for r in self._swc_rows:
            if q:
                hay = f"{r.instance_name} {r.swc_type_name} {r.os_application} core{r.core_id}".lower()
                if q not in hay:
                    continue
            filtered.append(r)

        self._visible_swcs = filtered
        was_reloading = self._reloading
        self._reloading = True
        try:
            self.swc_table.setRowCount(len(filtered))
            reselect = 0 if filtered else -1
            for idx, r in enumerate(filtered):
                badges: List[str] = ["Service" if r.is_service else "App"]
                if r.supports_multiple_instantiation:
                    badges.append("Multi")
                if not r.registered_in_ecuc:
                    badges.append("未登记")

                if r.health_status == "error":
                    st_text, st_color = f"异常 ({r.health_issue_count})", _ERR_COLOR
                elif r.health_status == "warning":
                    st_text = "未登记" if not r.registered_in_ecuc else f"待完善 ({r.health_issue_count})"
                    st_color = _WARN_COLOR
                else:
                    st_text, st_color = "就绪", _OK_COLOR

                items = [
                    _ro_item(r.instance_name, bold=True),
                    _ro_item(f"{r.os_application} / Core {r.core_id}"),
                    _ro_item(" | ".join(badges), color=_INFO_COLOR if r.supports_multiple_instantiation else None),
                    _ro_item(st_text, color=st_color, bold=r.health_status != "ok"),
                ]
                for c_idx, it in enumerate(items):
                    if c_idx == 0:
                        it.setData(Qt.UserRole, r.instance_name)
                    self.swc_table.setItem(idx, c_idx, it)
                if prev_name and r.instance_name == prev_name:
                    reselect = idx

            reg_cnt = sum(1 for r in self._swc_rows if r.registered_in_ecuc)
            unreg_cnt = sum(1 for r in self._swc_rows if not r.registered_in_ecuc)
            self.summary_label.setText(f"SWC 共 {len(self._swc_rows)} 个（已登记 {reg_cnt} / 未登记 {unreg_cnt}）")

            if reselect >= 0:
                self.swc_table.selectRow(reselect)
                self._load_selected_detail(filtered[reselect].instance_name)
            else:
                self._load_selected_detail(None)
        finally:
            self._reloading = was_reloading

    def _on_swc_selected(self) -> None:
        if self._reloading:
            return
        sel = self.swc_table.selectionModel().selectedRows() if self.swc_table.selectionModel() else []
        if not sel:
            self._load_selected_detail(None)
            return
        idx = sel[0].row()
        if 0 <= idx < len(self._visible_swcs):
            self._load_selected_detail(self._visible_swcs[idx].instance_name)

    def _load_selected_detail(self, instance_name: Optional[str]) -> None:
        self._selected_instance_name = instance_name
        detail = self.service.get_swc_component_detail(instance_name) if instance_name else None
        self._current_detail = detail

        if detail is None:
            self.detail_header_label.setText("请选择左侧 SWC 原型查看详情")
            for tbl in (
                self.ports_table,
                self.services_table,
                self.runnables_table,
                self.internal_data_table,
                self.ea_table,
            ):
                tbl.setRowCount(0)
            self.internal_data_empty_label.setVisible(True)
            self._on_port_row_selected()
            self._on_service_row_selected()
            return

        multi_tag = " [Multi-Inst]" if detail.supports_multiple_instantiation else ""
        reg_tag = " [未在 Rte 登记]" if not detail.registered_in_ecuc else ""
        self.detail_header_label.setText(
            f"{detail.instance_name} (类型: {detail.swc_type_name} | {detail.os_application} / Core {detail.core_id}{multi_tag}{reg_tag}) — {detail.health_summary}"
        )

        # Populate Sub-tab 0: Ports & Data Mapping
        self.ports_table.setRowCount(len(detail.ports))
        for idx, p in enumerate(detail.ports):
            comspec_lbl = f"QUEUED ({p.queue_length})" if p.is_queued else "NONQUEUED"
            st_col = (
                _ERR_COLOR
                if p.status in ("broken_com", "direction_mismatch")
                else (_OK_COLOR if p.status == "mapped" else (_INFO_COLOR if p.status == "inter_swc" else _MUTED_COLOR))
            )
            items = [
                _ro_item(p.port_name),
                _ro_item(p.direction, color=_INFO_COLOR if p.direction == "TX" else _WARN_COLOR, bold=True),
                _ro_item(p.interface_name),
                _ro_item(p.data_element_name),
                _ro_item(p.c_type),
                _ro_item(comspec_lbl, color=_INFO_COLOR if p.is_queued else None),
                _ro_item(p.access_kind),
                _ro_item(p.target_summary),
                _ro_item(p.status, color=st_col, bold=p.status in ("broken_com", "direction_mismatch")),
            ]
            for c_idx, it in enumerate(items):
                if c_idx == 0:
                    it.setData(Qt.UserRole, p)
                self.ports_table.setItem(idx, c_idx, it)
        self._on_port_row_selected()

        # Populate Sub-tab 1: Service Mapping
        self.services_table.setRowCount(len(detail.services))
        for idx, s in enumerate(detail.services):
            st_col = _ERR_COLOR if s.status == "broken" else (_OK_COLOR if s.status == "connected" else _WARN_COLOR)
            peer_str = f"{s.peer_component}.{s.peer_port}" if s.peer_component else "-"
            items = [
                _ro_item(s.port_name),
                _ro_item(s.direction, bold=True),
                _ro_item(s.interface_name),
                _ro_item(f"{s.interface_kind}{'(Srv)' if s.is_service else ''}"),
                _ro_item(peer_str),
                _ro_item(s.server_symbol or "-"),
                _ro_item(s.port_defined_args or "-"),
                _ro_item(s.status, color=st_col, bold=s.status == "broken"),
            ]
            for c_idx, it in enumerate(items):
                if c_idx == 0:
                    it.setData(Qt.UserRole, s)
                self.services_table.setItem(idx, c_idx, it)
        self._on_service_row_selected()

        # Populate Sub-tab 2: Runnables & Events
        self.runnables_table.setRowCount(len(detail.runnable_events))
        for idx, re_row in enumerate(detail.runnable_events):
            badge = _EV_BADGES.get(re_row.event_kind, re_row.event_kind)
            items = [
                _ro_item(re_row.runnable_name),
                _ro_item(re_row.symbol),
                _ro_item(re_row.event_name),
                _ro_item(badge, color=_INFO_COLOR if badge != "-" else None),
                _ro_item(re_row.trigger_summary or "-"),
                _ro_item(re_row.task_name or "-"),
                _ro_item("-" if re_row.position is None else str(re_row.position)),
                _ro_item(re_row.os_event or "-"),
                _ro_item("Yes" if re_row.can_be_concurrent else "No"),
            ]
            for c_idx, it in enumerate(items):
                self.runnables_table.setItem(idx, c_idx, it)

        # Populate Sub-tab 3: Internal Data (PIM / IRV)
        self.internal_data_empty_label.setVisible(not detail.internal_data)
        self.internal_data_table.setRowCount(len(detail.internal_data))
        for idx, id_row in enumerate(detail.internal_data):
            items = [
                _ro_item(id_row.kind, color=_INFO_COLOR if id_row.kind == "PIM" else _OK_COLOR, bold=True),
                _ro_item(id_row.short_name),
                _ro_item(id_row.c_type),
                _ro_item(id_row.init_value),
                _ro_item(id_row.access_summary),
                _ro_item(id_row.generated_api),
            ]
            for c_idx, it in enumerate(items):
                self.internal_data_table.setItem(idx, c_idx, it)

        # Populate Sub-tab 4: ExclusiveAreas
        self._populate_swc_ea_table(detail)

    def _populate_swc_ea_table(self, detail: SwcComponentDetail) -> None:
        was_reloading = self._reloading
        self._reloading = True
        try:
            os_res_list = self.service.list_os_resources()
            os_spin_list = self.service.list_os_spinlocks()
            self.ea_table.setRowCount(len(detail.exclusive_areas))
            for idx, ea in enumerate(detail.exclusive_areas):
                self.ea_table.setItem(idx, 0, _ro_item(ea.ea_name, bold=True))
                src_item = _ro_item("ECUC" if ea.configured else "仅 SWC 模型", color=_OK_COLOR if ea.configured else _WARN_COLOR)
                self.ea_table.setItem(idx, 1, src_item)

                mech_combo = QComboBox()
                _populate_mechanism_combo(mech_combo)
                if mech_combo.findData(ea.mechanism) >= 0:
                    mech_combo.setCurrentIndex(mech_combo.findData(ea.mechanism))
                mech_combo.setEnabled(detail.registered_in_ecuc)
                if not detail.registered_in_ecuc:
                    mech_combo.setToolTip("请先点击上方「从 Composition 自动发现并登记 SWC」后再修改保护机制")
                self.ea_table.setCellWidget(idx, 2, mech_combo)

                tgt_combo = QComboBox()
                self._configure_swc_ea_target(tgt_combo, ea.mechanism, ea.os_resource, ea.os_spinlock, os_res_list, os_spin_list)
                if not detail.registered_in_ecuc:
                    tgt_combo.setEnabled(False)
                self.ea_table.setCellWidget(idx, 3, tgt_combo)

                self.ea_table.setItem(idx, 4, _ro_item(", ".join(ea.referencing_runnables) or "-"))
                if ea.mechanism == "OS_RESOURCE" and not ea.os_resource:
                    st_it = _ro_item("缺少 OsResource", color=_ERR_COLOR)
                elif ea.mechanism == "OS_SPINLOCK" and not ea.os_spinlock:
                    st_it = _ro_item("缺少 OsSpinlock", color=_ERR_COLOR)
                elif ea.configured:
                    st_it = _ro_item("正常", color=_OK_COLOR)
                else:
                    st_it = _ro_item("将按默认关中断生成", color=_WARN_COLOR)
                self.ea_table.setItem(idx, 5, st_it)

                def _commit_ea(_val=None, inst=detail.instance_name, ea_row=ea, mc=mech_combo, tc=tgt_combo):
                    if self._reloading:
                        return
                    mech_val = mc.currentData() or mc.currentText()
                    tgt_val = tc.currentData() or ""
                    res_val = tgt_val if (mech_val == "OS_RESOURCE" and tgt_val) else None
                    spin_val = tgt_val if (mech_val == "OS_SPINLOCK" and tgt_val) else None
                    try:
                        self.service.update_swc_exclusive_area(
                            inst,
                            ea_row.ea_name,
                            mechanism=mech_val,
                            os_resource=res_val,
                            os_spinlock=spin_val,
                            ea_ref=ea_row.ea_ref,
                        )
                    except PreLockedError as exc:
                        QMessageBox.warning(self, "受基线 Pre 锁保护", f"无法修改 SWC 临界区 '{ea_row.ea_name}'：\n{exc}")
                        self._load_selected_detail(inst)
                        return
                    self._load_selected_detail(inst)
                    self.config_changed.emit()

                mech_combo.currentIndexChanged.connect(_commit_ea)
                tgt_combo.currentIndexChanged.connect(_commit_ea)
        finally:
            self._reloading = was_reloading

    @staticmethod
    def _configure_swc_ea_target(
        combo: QComboBox,
        mechanism: str,
        os_resource: Optional[str],
        os_spinlock: Optional[str],
        os_resources: List[str],
        os_spinlocks: List[str],
    ) -> None:
        combo.clear()
        if mechanism == "OS_RESOURCE":
            combo.setEnabled(True)
            combo.addItem("(请选择 OsResource)", "")
            names = list(os_resources)
            if os_resource and os_resource not in names:
                names.append(os_resource)
            for n in names:
                combo.addItem(n, n)
            combo.setCurrentIndex(max(0, combo.findData(os_resource or "")))
        elif mechanism == "OS_SPINLOCK":
            combo.setEnabled(True)
            combo.addItem("(请选择 OsSpinlock)", "")
            names = list(os_spinlocks)
            if os_spinlock and os_spinlock not in names:
                names.append(os_spinlock)
            for n in names:
                combo.addItem(n, n)
            combo.setCurrentIndex(max(0, combo.findData(os_spinlock or "")))
        else:
            combo.setEnabled(False)
            combo.addItem("-", "")

    def _current_port_detail(self) -> Optional[SwcPortDetailRow]:
        sel = self.ports_table.selectionModel().selectedRows() if self.ports_table.selectionModel() else []
        if not sel:
            return None
        it = self.ports_table.item(sel[0].row(), 0)
        return it.data(Qt.UserRole) if it is not None else None

    def _on_port_row_selected(self) -> None:
        p = self._current_port_detail()
        self.port_com_combo.clear()
        if p is None or self._current_detail is None:
            self.port_sel_label.setText("未选中 SR 端口")
            self.port_bind_btn.setEnabled(False)
            self.port_unbind_btn.setEnabled(False)
            return
        self.port_sel_label.setText(f"{self._current_detail.instance_name}.{p.port_name} ({p.direction})")
        avail = self.service.list_available_com_signals(direction=p.direction) or self.service.list_available_com_signals(direction=None)
        for sig_name, sig_dir, sys_leaf in avail:
            lbl = f"{sig_name} [{sig_dir or '?'}]" + (f" ({sys_leaf})" if sys_leaf else "")
            self.port_com_combo.addItem(lbl, sig_name)
        dm = p.data_mapping_row
        if dm and dm.com_signal_name:
            idx = self.port_com_combo.findData(dm.com_signal_name)
            if idx >= 0:
                self.port_com_combo.setCurrentIndex(idx)
        self.port_bind_btn.setEnabled(self.port_com_combo.count() > 0)
        self.port_unbind_btn.setEnabled(bool(dm and dm.status in ("mapped", "broken_com", "direction_mismatch")))

    def _on_bind_port(self) -> None:
        p = self._current_port_detail()
        sig_name = self.port_com_combo.currentData()
        if p is None or not sig_name or self._current_detail is None:
            return
        inst_name = self._current_detail.instance_name
        self.service.set_data_mapping(
            inst_name,
            p.port_name,
            sig_name,
            data_element=p.data_element_name,
            direction=p.direction,
        )
        self.reload()
        self.select_instance(inst_name, sub_tab=0)
        self.config_changed.emit()

    def _on_unbind_port(self) -> None:
        p = self._current_port_detail()
        if p is None or self._current_detail is None:
            return
        inst_name = self._current_detail.instance_name
        if self.service.clear_data_mapping(inst_name, p.port_name):
            self.reload()
            self.select_instance(inst_name, sub_tab=0)
            self.config_changed.emit()

    def _current_service_detail(self) -> Optional[SwcServiceDetailRow]:
        sel = self.services_table.selectionModel().selectedRows() if self.services_table.selectionModel() else []
        if not sel:
            return None
        it = self.services_table.item(sel[0].row(), 0)
        return it.data(Qt.UserRole) if it is not None else None

    def _on_service_row_selected(self) -> None:
        s = self._current_service_detail()
        self.srv_provider_combo.clear()
        if s is None or s.direction != "R" or self._current_detail is None:
            self.srv_sel_label.setText("未选中服务/模式 R-Port")
            self.srv_connect_btn.setEnabled(False)
            self.srv_disconnect_btn.setEnabled(False)
            return
        self.srv_sel_label.setText(f"{self._current_detail.instance_name}.{s.port_name}")
        cands = self.service.list_compatible_provider_ports(self._current_detail.instance_name, s.port_name)
        for prov_c, prov_p, ifn in cands:
            self.srv_provider_combo.addItem(f"{prov_c}.{prov_p} ({ifn})", (prov_c, prov_p))
        if s.peer_component and s.peer_port:
            for i in range(self.srv_provider_combo.count()):
                if tuple(self.srv_provider_combo.itemData(i) or ()) == (s.peer_component, s.peer_port):
                    self.srv_provider_combo.setCurrentIndex(i)
                    break
        self.srv_connect_btn.setEnabled(self.srv_provider_combo.count() > 0)
        self.srv_disconnect_btn.setEnabled(s.status in ("connected", "broken"))

    def _on_connect_service(self) -> None:
        s = self._current_service_detail()
        target = self.srv_provider_combo.currentData()
        if s is None or not target or self._current_detail is None:
            return
        inst_name = self._current_detail.instance_name
        self.service.connect_ports(inst_name, s.port_name, target[0], target[1])
        self.reload()
        self.select_instance(inst_name, sub_tab=1)
        self.config_changed.emit()

    def _on_disconnect_service(self) -> None:
        s = self._current_service_detail()
        if s is None or self._current_detail is None:
            return
        inst_name = self._current_detail.instance_name
        if self.service.disconnect_port(inst_name, s.port_name):
            self.reload()
            self.select_instance(inst_name, sub_tab=1)
            self.config_changed.emit()

    def _on_discover_swcs(self) -> None:
        from PySide6.QtWidgets import QDialog

        from .auto_fix_confirm_dialog import AutoFixConfirmDialog, AutoFixItem

        preview_lines = self.service.preview_solving_action("discover_swc_instances")
        item = AutoFixItem(
            item_id="rte:discover_swc_instances_tab",
            title="从 Composition 自动发现并登记 SWC",
            severity="warning",
            code="SWC_UNREGISTERED_PROTOTYPE",
            module_name="Rte",
            location="/Rte",
            cause="已扫描的 System Extract / Composition ARXML 中存在尚未在 Rte 中登记的 SWC 原型实例。",
            plan="预期具体变更：\n" + "\n".join(preview_lines),
            risk_note="仅补充缺失的 RteSwComponentInstance，不覆盖已有 SWC 配置；点「取消」或「恢复」可回滚，点「确定」后支持 Ctrl+Z 撤销。",
        )
        dialog = AutoFixConfirmDialog([item], batch=False, parent=self)
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return

        added = self.service.sync_swc_instances_from_composition()
        self.reload()
        if added > 0:
            self.config_changed.emit()
