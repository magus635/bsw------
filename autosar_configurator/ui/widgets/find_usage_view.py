"""Unified Find & Reverse Reference Usage bottom dock widget."""

from typing import Any, List, Optional, Tuple

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QComboBox,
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


class FindUsageView(QWidget):
    """Centralized bottom dock for global configuration search and non-modal reverse references."""

    item_requested = Signal(str, str)  # container_path, parameter_name

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._project = None
        self._config_manager = None
        self._mode = "find"  # "find" | "usage"
        self._setup_ui()

    def _setup_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(2, 2, 2, 2)
        layout.setSpacing(2)

        toolbar = QFrame()
        toolbar.setObjectName("FindUsageToolbar")
        tb = QHBoxLayout(toolbar)
        tb.setContentsMargins(5, 2, 5, 2)
        tb.setSpacing(6)

        self.status_label = QLabel("Find / Usage Ready")
        tb.addWidget(self.status_label)

        self.scope_combo = QComboBox()
        self.scope_combo.addItems(["All", "Containers", "Parameters", "References"])
        tb.addWidget(self.scope_combo)

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search container name, parameter, value, or ref target...")
        self.search_input.setClearButtonEnabled(True)
        self.search_input.returnPressed.connect(lambda: self.search(self.search_input.text(), self.scope_combo.currentText()))
        tb.addWidget(self.search_input, 1)

        self.search_btn = QPushButton("🔍 Search")
        self.search_btn.clicked.connect(lambda: self.search(self.search_input.text(), self.scope_combo.currentText()))
        tb.addWidget(self.search_btn)

        self.clear_btn = QPushButton("Clear")
        self.clear_btn.clicked.connect(self.clear)
        tb.addWidget(self.clear_btn)

        layout.addWidget(toolbar)

        self.tree = QTreeWidget()
        self.tree.setHeaderLabels(["Kind", "Module", "Item / Via", "Path", "Detail"])
        self.tree.setRootIsDecorated(False)
        self.tree.setAlternatingRowColors(True)
        header = self.tree.header()
        header.setSectionResizeMode(QHeaderView.Interactive)
        header.setSectionResizeMode(3, QHeaderView.Stretch)
        self.tree.itemDoubleClicked.connect(self._on_item_double_clicked)
        layout.addWidget(self.tree)

    def set_project(self, project=None, config_manager=None) -> None:
        """Bind active project or single ConfigurationManager for searches."""
        self._project = project
        self._config_manager = config_manager

    def clear(self) -> None:
        self.tree.clear()
        self.search_input.clear()
        self._mode = "find"
        self.status_label.setText("Find / Usage Ready")

    def show_usages(
        self,
        target_container: Any,
        usages: List[Tuple[str, str, str]],
    ) -> None:
        """Display non-modal reverse-reference usages (Where Used) for ``target_container``."""
        self._mode = "usage"
        self.tree.clear()
        target_name = getattr(target_container, "short_name", str(target_container))
        for src_path, ref_name, target_path in usages:
            mod_name = src_path.strip("/").split("/", 1)[0] if src_path and src_path.startswith("/") else "Unknown"
            item = QTreeWidgetItem([
                "Usage",
                mod_name,
                f"via {ref_name}",
                src_path or "(Unknown Source)",
                target_path or target_name,
            ])
            item.setData(0, Qt.UserRole, (src_path or "", ref_name or ""))
            self.tree.addTopLevelItem(item)
        self.status_label.setText(f"Where Used: {target_name} ({len(usages)} references)")

    def search(self, query: str, scope: str = "All") -> int:
        """Execute global search across loaded modules and return matched row count."""
        self._mode = "find"
        self.tree.clear()
        kw = (query or "").strip().lower()
        if not kw:
            self.status_label.setText("Enter search query")
            return 0

        mgr_pairs: List[Tuple[str, Any]] = []
        if self._project is not None and getattr(self._project, "module_managers", None):
            mgr_pairs = sorted(self._project.module_managers.items())
        elif self._config_manager is not None and getattr(self._config_manager, "configuration", None) is not None:
            mod_name = getattr(getattr(self._config_manager, "module_def", None), "short_name", None) or getattr(
                self._config_manager.configuration, "short_name", "Module"
            )
            mgr_pairs = [(mod_name, self._config_manager)]

        matches = 0
        for mod_name, mgr in mgr_pairs:
            cfg = getattr(mgr, "configuration", None)
            if cfg is None:
                continue
            matches += self._search_containers(mod_name, cfg.containers, f"/{mod_name}", kw, scope)

        self.status_label.setText(f"Find '{query.strip()}': {matches} matches")
        return matches

    def _search_containers(
        self,
        mod_name: str,
        containers: List[Any],
        prefix: str,
        kw: str,
        scope: str,
    ) -> int:
        count = 0
        for cont in containers or []:
            cpath = f"{prefix}/{cont.short_name}"
            if scope in ("All", "Containers") and (kw in cont.short_name.lower() or kw in cpath.lower()):
                it = QTreeWidgetItem(["Container", mod_name, cont.short_name, cpath, cont.definition_ref or ""])
                it.setData(0, Qt.UserRole, (cpath, ""))
                self.tree.addTopLevelItem(it)
                count += 1
            if scope in ("All", "Parameters"):
                for pname, pv in (getattr(cont, "parameter_values", None) or {}).items():
                    vstr = "" if pv.value is None else str(pv.value)
                    if kw in pname.lower() or kw in vstr.lower():
                        it = QTreeWidgetItem(["Parameter", mod_name, pname, cpath, f"= {vstr}"])
                        it.setData(0, Qt.UserRole, (cpath, pname))
                        self.tree.addTopLevelItem(it)
                        count += 1
            if scope in ("All", "References"):
                for rname, rv in (getattr(cont, "reference_values", None) or {}).items():
                    tstr = str(getattr(rv, "value_ref", "") or "")
                    if kw in rname.lower() or kw in tstr.lower():
                        it = QTreeWidgetItem(["Reference", mod_name, rname, cpath, f"-> {tstr}"])
                        it.setData(0, Qt.UserRole, (cpath, rname))
                        self.tree.addTopLevelItem(it)
                        count += 1
            count += self._search_containers(
                mod_name,
                getattr(cont, "sub_containers", None) or [],
                cpath,
                kw,
                scope,
            )
        return count

    def _on_item_double_clicked(self, item: QTreeWidgetItem, _col: int) -> None:
        payload = item.data(0, Qt.UserRole)
        if isinstance(payload, tuple) and len(payload) == 2 and payload[0]:
            self.item_requested.emit(str(payload[0]), str(payload[1]))
