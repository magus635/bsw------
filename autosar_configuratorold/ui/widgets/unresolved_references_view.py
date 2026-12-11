"""Unresolved References view for tracking broken cross-module / intra-module references."""

from typing import Dict, List, Optional, Tuple

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QColor
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QPushButton,
    QTreeWidget,
    QTreeWidgetItem,
    QVBoxLayout,
    QWidget,
)


class UnresolvedReferencesView(QWidget):
    """Centralized view listing unresolved ECUC references with double-click navigation."""

    item_requested = Signal(str, str)  # container_path, ref_name
    refresh_requested = Signal()

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._records: List[Dict[str, str]] = []
        self._setup_ui()

    def _setup_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(2, 2, 2, 2)
        layout.setSpacing(2)

        toolbar = QFrame()
        toolbar.setObjectName("UnresolvedRefsToolbar")
        tb_layout = QHBoxLayout(toolbar)
        tb_layout.setContentsMargins(4, 2, 4, 2)
        tb_layout.setSpacing(6)

        self.summary_label = QLabel("0 unresolved references")
        tb_layout.addWidget(self.summary_label)

        self.filter_input = QLineEdit()
        self.filter_input.setPlaceholderText("Filter unresolved references...")
        self.filter_input.setClearButtonEnabled(True)
        self.filter_input.textChanged.connect(self._render_rows)
        tb_layout.addWidget(self.filter_input, 1)

        self.refresh_btn = QPushButton("Refresh")
        self.refresh_btn.clicked.connect(self.refresh_requested.emit)
        tb_layout.addWidget(self.refresh_btn)

        layout.addWidget(toolbar)

        self.tree = QTreeWidget()
        self.tree.setHeaderLabels(["Module", "Source Container", "Reference", "Broken Target Path"])
        self.tree.setRootIsDecorated(False)
        self.tree.setAlternatingRowColors(True)
        self.tree.itemDoubleClicked.connect(self._on_item_double_clicked)

        header = self.tree.header()
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(3, QHeaderView.Stretch)

        layout.addWidget(self.tree)

    def refresh_from_project(self, project=None, config_manager=None) -> int:
        """Scan loaded module configurations for broken or unresolved references."""
        records: List[Dict[str, str]] = []

        managers: List[Tuple[str, object]] = []
        if project is not None and getattr(project, "module_managers", None):
            managers = list(project.module_managers.items())
        elif config_manager is not None and getattr(config_manager, "configuration", None) is not None:
            mod_name = getattr(getattr(config_manager, "module_def", None), "short_name", None) or (
                getattr(config_manager.configuration, "short_name", "") or "Module"
            )
            managers = [(mod_name, config_manager)]

        for mod_name, mgr in managers:
            cfg = getattr(mgr, "configuration", None)
            if cfg is None:
                continue
            self._scan_containers(
                mod_name,
                getattr(cfg, "containers", None) or [],
                project=project,
                single_cfg=cfg,
                out=records,
            )

        self._records = records
        self._render_rows()
        count = len(records)
        self.summary_label.setText(
            f"{count} unresolved reference{'s' if count != 1 else ''}"
        )
        return count

    def _scan_containers(self, mod_name: str, containers, *, project, single_cfg, out: List[Dict[str, str]]) -> None:
        for container in containers:
            container_path = container.get_path() if hasattr(container, "get_path") else ""
            for ref_name, ref_val in (getattr(container, "reference_values", None) or {}).items():
                self._check_ref(mod_name, container_path, ref_name, ref_val, project=project, single_cfg=single_cfg, out=out)
            for ref_name, ref_list in (getattr(container, "multi_reference_values", None) or {}).items():
                for idx, ref_val in enumerate(ref_list or ()):
                    self._check_ref(
                        mod_name,
                        container_path,
                        f"{ref_name}[{idx}]",
                        ref_val,
                        project=project,
                        single_cfg=single_cfg,
                        out=out,
                    )
            sub_containers = getattr(container, "sub_containers", None) or []
            if sub_containers:
                self._scan_containers(mod_name, sub_containers, project=project, single_cfg=single_cfg, out=out)

    @staticmethod
    def _is_unresolved(ref_val, *, project, single_cfg) -> Tuple[bool, str]:
        if ref_val is None:
            return False, ""
        target_path = (getattr(ref_val, "value_ref", None) or "").strip()
        if not target_path:
            return False, ""

        res_err = getattr(ref_val, "resolution_error", None)
        if res_err is not None:
            err_msg = res_err.to_user_message() if hasattr(res_err, "to_user_message") else str(res_err)
            return True, f"{target_path} ({err_msg})" if err_msg else target_path

        if getattr(ref_val, "is_foreign_reference", False):
            return False, ""

        if getattr(ref_val, "is_resolved", False):
            return False, ""

        # Fallback lookup when resolution hasn't populated is_resolved yet
        found = None
        if project is not None and hasattr(project, "get_instance_by_path"):
            found = project.get_instance_by_path(target_path)
        elif single_cfg is not None and hasattr(single_cfg, "get_instance_by_path"):
            found = single_cfg.get_instance_by_path(target_path)

        if found is None:
            return True, target_path
        return False, ""

    def _check_ref(
        self,
        mod_name: str,
        container_path: str,
        ref_name: str,
        ref_val,
        *,
        project,
        single_cfg,
        out: List[Dict[str, str]],
    ) -> None:
        broken, display_target = self._is_unresolved(ref_val, project=project, single_cfg=single_cfg)
        if broken:
            out.append(
                {
                    "module": mod_name,
                    "container_path": container_path,
                    "ref_name": ref_name,
                    "target": display_target,
                }
            )

    def _render_rows(self) -> None:
        self.tree.clear()
        kw = self.filter_input.text().strip().lower()
        for rec in self._records:
            if kw:
                haystack = f"{rec['module']} {rec['container_path']} {rec['ref_name']} {rec['target']}".lower()
                if kw not in haystack:
                    continue
            item = QTreeWidgetItem([rec["module"], rec["container_path"], rec["ref_name"], rec["target"]])
            item.setForeground(3, QColor("#b00020"))
            item.setData(0, Qt.UserRole, (rec["container_path"], rec["ref_name"]))
            item.setToolTip(3, rec["target"])
            self.tree.addTopLevelItem(item)

    def _on_item_double_clicked(self, item: QTreeWidgetItem, _column: int) -> None:
        payload = item.data(0, Qt.UserRole)
        if isinstance(payload, tuple) and len(payload) == 2:
            container_path, ref_name = payload
            if container_path:
                self.item_requested.emit(container_path, ref_name)
