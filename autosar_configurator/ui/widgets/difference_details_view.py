"""Difference Details dock widget comparing Active ECUC values against baselines/defaults."""

from typing import Any, Dict, List, Optional, Tuple

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QColor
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


def parse_flattened_key_target(flat_key: str) -> Tuple[str, str]:
    """Convert ``P:/Mod/Cont.Param`` / ``R:/Mod/Cont.Ref`` / ``C:/Mod/Cont`` to ``(container_path, param_name)``."""
    body = flat_key[2:] if len(flat_key) > 2 and flat_key[1] == ":" else flat_key
    if flat_key.startswith(("P:", "R:")) and "." in body:
        cpath, pname = body.rsplit(".", 1)
        return cpath, pname
    return body, ""


def _fmt_val(val: Any) -> str:
    if val is None:
        return "<unset>"
    if isinstance(val, tuple):
        return "[" + ", ".join(str(v) for v in val) + "]"
    return str(val)


def _find_param_def(module_def: Any, def_ref: Optional[str]):
    if module_def is None or not def_ref:
        return None
    parts = [p for p in str(def_ref).strip("/").split("/") if p]
    # Traverse module_def containers and parameter/reference defs recursively
    def _walk_cdef(cdef, target_ref: str):
        for pdef in (getattr(cdef, "parameters", None) or {}).values():
            if getattr(pdef, "definition_ref", None) == target_ref:
                return pdef
        for rdef in (getattr(cdef, "references", None) or {}).values():
            if getattr(rdef, "definition_ref", None) == target_ref:
                return rdef
        for sub in (getattr(cdef, "sub_containers", None) or {}).values():
            found = _walk_cdef(sub, target_ref)
            if found is not None:
                return found
        return None

    for cdef in (getattr(module_def, "containers", None) or {}).values():
        found = _walk_cdef(cdef, def_ref)
        if found is not None:
            return found
    if parts:
        leaf = parts[-1]
        for cdef in (getattr(module_def, "containers", None) or {}).values():
            pdef = (getattr(cdef, "parameters", None) or {}).get(leaf)
            if pdef is not None:
                return pdef
    return None


class DifferenceDetailsView(QWidget):
    """Centralized bottom dock displaying Active vs Baseline / Default configuration diffs."""

    item_requested = Signal(str, str)  # container_path, parameter_name

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._project = None
        self._config_manager = None
        self._rows: List[Dict[str, str]] = []
        self._setup_ui()

    def _setup_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(2, 2, 2, 2)
        layout.setSpacing(2)

        toolbar = QFrame()
        toolbar.setObjectName("DifferenceToolbar")
        tb = QHBoxLayout(toolbar)
        tb.setContentsMargins(5, 2, 5, 2)
        tb.setSpacing(6)

        self.summary_label = QLabel("0 differences")
        tb.addWidget(self.summary_label)

        self.module_combo = QComboBox()
        self.module_combo.addItem("All Modules")
        self.module_combo.currentTextChanged.connect(self._render_rows)
        tb.addWidget(self.module_combo)

        self.status_combo = QComboBox()
        self.status_combo.addItems(["All", "Modified", "Added", "Removed"])
        self.status_combo.currentTextChanged.connect(self._render_rows)
        tb.addWidget(self.status_combo)

        self.filter_input = QLineEdit()
        self.filter_input.setPlaceholderText("Filter path, value, or origin...")
        self.filter_input.setClearButtonEnabled(True)
        self.filter_input.textChanged.connect(self._render_rows)
        tb.addWidget(self.filter_input, 1)

        self.refresh_btn = QPushButton("Refresh")
        self.refresh_btn.clicked.connect(lambda: self.refresh(self._project, self._config_manager))
        tb.addWidget(self.refresh_btn)

        layout.addWidget(toolbar)

        self.tree = QTreeWidget()
        self.tree.setHeaderLabels(["Module", "Path", "Origin", "Baseline / Default", "Active Value", "Status"])
        self.tree.setRootIsDecorated(False)
        self.tree.setAlternatingRowColors(True)
        header = self.tree.header()
        header.setSectionResizeMode(QHeaderView.Interactive)
        header.setSectionResizeMode(1, QHeaderView.Stretch)
        header.setSectionResizeMode(5, QHeaderView.ResizeToContents)
        self.tree.itemDoubleClicked.connect(self._on_item_double_clicked)
        layout.addWidget(self.tree)

    def refresh(self, project=None, config_manager=None) -> None:
        """Recompute diffs from project baselines or module definition defaults."""
        from ...core.baseline.values import flatten, values_equal

        self._project = project
        self._config_manager = config_manager
        rows: List[Dict[str, str]] = []
        modules: List[str] = []

        mgr_pairs: List[Tuple[str, Any]] = []
        if project is not None and getattr(project, "module_managers", None):
            mgr_pairs = sorted(project.module_managers.items())
        elif config_manager is not None and getattr(config_manager, "configuration", None) is not None:
            mod_name = getattr(getattr(config_manager, "module_def", None), "short_name", None) or getattr(
                config_manager.configuration, "short_name", "Module"
            )
            mgr_pairs = [(mod_name, config_manager)]

        baselines = getattr(project, "baselines", None) or {} if project is not None else {}

        for mod_name, mgr in mgr_pairs:
            cfg = getattr(mgr, "configuration", None)
            if cfg is None:
                continue
            modules.append(mod_name)
            baseline = baselines.get(mod_name)
            base_cfg = getattr(baseline, "base_config", None) if baseline is not None else None
            if base_cfg is not None:
                active_flat = flatten(cfg, mod_name)
                base_flat = flatten(base_cfg, mod_name)
                origins_map = mgr.origins() if callable(getattr(mgr, "origins", None)) else {}
                for key in sorted(set(active_flat.keys()) | set(base_flat.keys())):
                    in_act = key in active_flat
                    in_base = key in base_flat
                    origin_obj = origins_map.get(key)
                    origin_str = origin_obj.value.upper() if origin_obj is not None else "USER"
                    if in_act and not in_base:
                        rows.append({
                            "module": mod_name,
                            "key": key,
                            "path": key[2:] if len(key) > 2 and key[1] == ":" else key,
                            "origin": origin_str,
                            "base": "<absent>",
                            "active": _fmt_val(active_flat[key]),
                            "status": "Added",
                        })
                    elif in_base and not in_act:
                        rows.append({
                            "module": mod_name,
                            "key": key,
                            "path": key[2:] if len(key) > 2 and key[1] == ":" else key,
                            "origin": "BASELINE",
                            "base": _fmt_val(base_flat[key]),
                            "active": "<removed>",
                            "status": "Removed",
                        })
                    elif not values_equal(active_flat[key], base_flat[key]):
                        rows.append({
                            "module": mod_name,
                            "key": key,
                            "path": key[2:] if len(key) > 2 and key[1] == ":" else key,
                            "origin": origin_str,
                            "base": _fmt_val(base_flat[key]),
                            "active": _fmt_val(active_flat[key]),
                            "status": "Modified",
                        })
            else:
                # Compare scalar parameter values against definition defaults when no Format 8 baseline is attached
                mod_def = getattr(mgr, "module_def", None)
                self._collect_default_diffs(mod_name, mod_def, cfg.containers, f"/{mod_name}", rows)

        self._rows = rows

        cur_mod = self.module_combo.currentText()
        self.module_combo.blockSignals(True)
        self.module_combo.clear()
        self.module_combo.addItem("All Modules")
        for m in sorted(set(modules)):
            self.module_combo.addItem(m)
        idx = self.module_combo.findText(cur_mod)
        self.module_combo.setCurrentIndex(idx if idx >= 0 else 0)
        self.module_combo.blockSignals(False)

        self._render_rows()

    def _collect_default_diffs(
        self,
        mod_name: str,
        mod_def: Any,
        containers: List[Any],
        prefix: str,
        out_rows: List[Dict[str, str]],
    ) -> None:
        from ...core.baseline.values import values_equal

        for cont in containers or []:
            cpath = f"{prefix}/{cont.short_name}"
            for pname, pval in (getattr(cont, "parameter_values", None) or {}).items():
                pdef = _find_param_def(mod_def, getattr(pval, "definition_ref", None))
                def_val = getattr(pdef, "default_value", None) if pdef is not None else None
                if def_val is not None and not values_equal(pval.value, def_val):
                    key = f"P:{cpath}.{pname}"
                    out_rows.append({
                        "module": mod_name,
                        "key": key,
                        "path": f"{cpath}.{pname}",
                        "origin": "USER (vs Default)",
                        "base": _fmt_val(def_val),
                        "active": _fmt_val(pval.value),
                        "status": "Modified",
                    })
            self._collect_default_diffs(
                mod_name,
                mod_def,
                getattr(cont, "sub_containers", None) or [],
                cpath,
                out_rows,
            )

    def _render_rows(self) -> None:
        self.tree.clear()
        mod_filter = self.module_combo.currentText()
        status_filter = self.status_combo.currentText()
        kw = self.filter_input.text().strip().lower()
        shown = 0

        for r in self._rows:
            if mod_filter and mod_filter != "All Modules" and r["module"] != mod_filter:
                continue
            if status_filter and status_filter != "All" and r["status"] != status_filter:
                continue
            if kw:
                hay = f"{r['module']} {r['path']} {r['origin']} {r['base']} {r['active']} {r['status']}".lower()
                if kw not in hay:
                    continue
            it = QTreeWidgetItem([
                r["module"],
                r["path"],
                r["origin"],
                r["base"],
                r["active"],
                r["status"],
            ])
            it.setData(0, Qt.UserRole, r["key"])
            if r["status"] == "Removed":
                it.setForeground(5, QColor("#b00020"))
            elif r["status"] == "Added":
                it.setForeground(5, QColor("#1b7f37"))
            else:
                it.setForeground(5, QColor("#a65e00"))
            self.tree.addTopLevelItem(it)
            shown += 1

        self.summary_label.setText(f"{shown} differences (total {len(self._rows)})")

    def _on_item_double_clicked(self, item: QTreeWidgetItem, _col: int) -> None:
        key = item.data(0, Qt.UserRole) or ""
        cpath, pname = parse_flattened_key_target(str(key))
        if cpath:
            self.item_requested.emit(cpath, pname)
