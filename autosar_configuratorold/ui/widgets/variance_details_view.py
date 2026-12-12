"""Variance Details dock widget comparing parameter values across project variants."""

from typing import Any, Dict, List, Optional, Tuple

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QColor, QFont
from PySide6.QtWidgets import (
    QCheckBox,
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


def _split_override_key(module_name: str, raw_key: str) -> Tuple[str, str]:
    """Split ``/Module/Cont/Sub.Param`` or ``Cont/Sub.Param`` into ``(container_path, param_name)``."""
    text = str(raw_key or "").strip()
    if "." in text:
        cpath, pname = text.rsplit(".", 1)
    else:
        cpath, pname = text, ""
    if not cpath.startswith("/"):
        cpath = f"/{module_name}/{cpath}"
    elif not cpath.startswith(f"/{module_name}"):
        cpath = f"/{module_name}{cpath}"
    return cpath, pname


def _resolve_base_value(cfg: Any, container_path: str, param_name: str) -> Any:
    if cfg is None or not container_path or not param_name:
        return None
    parts = [p for p in container_path.strip("/").split("/") if p]
    if parts and parts[0] == getattr(cfg, "short_name", None):
        parts = parts[1:]
    if not parts:
        p = (getattr(cfg, "parameter_values", None) or {}).get(param_name)
        return p.value if p is not None else None
    cur_list = getattr(cfg, "containers", None) or []
    cur = None
    for part in parts:
        cur = next((c for c in cur_list if getattr(c, "short_name", None) == part), None)
        if cur is None:
            return None
        cur_list = getattr(cur, "sub_containers", None) or []
    pv = (getattr(cur, "parameter_values", None) or {}).get(param_name)
    if pv is not None:
        return pv.value
    rv = (getattr(cur, "reference_values", None) or {}).get(param_name)
    if rv is not None:
        return rv.value_ref
    return None


class VarianceDetailsView(QWidget):
    """Bottom dock showing side-by-side parameter values across configured ECU variants."""

    item_requested = Signal(str, str)  # container_path, parameter_name

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._project = None
        self._config_manager = None
        self._variants: List[str] = []
        self._rows: List[Dict[str, Any]] = []
        self._setup_ui()

    def _setup_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(2, 2, 2, 2)
        layout.setSpacing(2)

        toolbar = QFrame()
        toolbar.setObjectName("VarianceToolbar")
        tb = QHBoxLayout(toolbar)
        tb.setContentsMargins(5, 2, 5, 2)
        tb.setSpacing(6)

        self.summary_label = QLabel("0 variants")
        tb.addWidget(self.summary_label)

        self.module_combo = QComboBox()
        self.module_combo.addItem("All Modules")
        self.module_combo.currentTextChanged.connect(self._render_rows)
        tb.addWidget(self.module_combo)

        self.only_overrides_chk = QCheckBox("Only Variant Overrides")
        self.only_overrides_chk.setChecked(True)
        self.only_overrides_chk.toggled.connect(lambda _c: self.refresh(self._project, self._config_manager))
        tb.addWidget(self.only_overrides_chk)

        self.filter_input = QLineEdit()
        self.filter_input.setPlaceholderText("Filter module, path, or variant value...")
        self.filter_input.setClearButtonEnabled(True)
        self.filter_input.textChanged.connect(self._render_rows)
        tb.addWidget(self.filter_input, 1)

        self.refresh_btn = QPushButton("Refresh")
        self.refresh_btn.clicked.connect(lambda: self.refresh(self._project, self._config_manager))
        tb.addWidget(self.refresh_btn)

        layout.addWidget(toolbar)

        self.tree = QTreeWidget()
        self.tree.setHeaderLabels(["Module", "Path", "Base Value"])
        self.tree.setRootIsDecorated(False)
        self.tree.setAlternatingRowColors(True)
        self.tree.itemDoubleClicked.connect(self._on_item_double_clicked)
        layout.addWidget(self.tree)

    def refresh(self, project=None, config_manager=None) -> None:
        """Scan project variants and ``variant_overrides`` across all loaded modules."""
        self._project = project
        self._config_manager = config_manager

        variants_set: List[str] = []
        if project is not None:
            for v in getattr(project, "variants", None) or []:
                if v and v not in variants_set and v != "Default":
                    variants_set.append(v)

        mgr_pairs: List[Tuple[str, Any]] = []
        if project is not None and getattr(project, "module_managers", None):
            mgr_pairs = sorted(project.module_managers.items())
        elif config_manager is not None and getattr(config_manager, "configuration", None) is not None:
            mod_name = getattr(getattr(config_manager, "module_def", None), "short_name", None) or getattr(
                config_manager.configuration, "short_name", "Module"
            )
            mgr_pairs = [(mod_name, config_manager)]

        for _mod_name, mgr in mgr_pairs:
            cfg = getattr(mgr, "configuration", None)
            ov_map = getattr(cfg, "variant_overrides", None) or {}
            for v in ov_map.keys():
                if v and v not in variants_set and v != "Default":
                    variants_set.append(v)

        self._variants = variants_set
        rows: List[Dict[str, Any]] = []
        modules: List[str] = []
        only_ov = self.only_overrides_chk.isChecked()

        for mod_name, mgr in mgr_pairs:
            cfg = getattr(mgr, "configuration", None)
            if cfg is None:
                continue
            modules.append(mod_name)
            ov_map = getattr(cfg, "variant_overrides", None) or {}

            overridden_keys: List[str] = []
            seen_keys = set()
            for v in self._variants:
                for pkey in sorted((ov_map.get(v) or {}).keys()):
                    cpath, pname = _split_override_key(mod_name, pkey)
                    canon = f"{cpath}.{pname}" if pname else cpath
                    if canon not in seen_keys:
                        seen_keys.add(canon)
                        overridden_keys.append(canon)

            for canon in overridden_keys:
                cpath, pname = canon.rsplit(".", 1) if "." in canon else (canon, "")
                base_val = _resolve_base_value(cfg, cpath, pname)
                var_vals: Dict[str, Any] = {}
                for v in self._variants:
                    vdict = ov_map.get(v) or {}
                    # Match either canonical key or raw key
                    if canon in vdict:
                        var_vals[v] = vdict[canon]
                    else:
                        matched = next(
                            (val for rk, val in vdict.items() if _split_override_key(mod_name, rk) == (cpath, pname)),
                            None,
                        )
                        if matched is not None:
                            var_vals[v] = matched
                rows.append({
                    "module": mod_name,
                    "path": canon,
                    "cpath": cpath,
                    "pname": pname,
                    "base": "<unset>" if base_val is None else str(base_val),
                    "variants": var_vals,
                })

            if not only_ov:
                self._collect_non_overridden(mod_name, cfg.containers, f"/{mod_name}", seen_keys, rows)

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

    def _collect_non_overridden(
        self,
        mod_name: str,
        containers: List[Any],
        prefix: str,
        seen_keys: set,
        out_rows: List[Dict[str, Any]],
    ) -> None:
        for cont in containers or []:
            cpath = f"{prefix}/{cont.short_name}"
            for pname, pv in (getattr(cont, "parameter_values", None) or {}).items():
                canon = f"{cpath}.{pname}"
                if canon not in seen_keys:
                    seen_keys.add(canon)
                    out_rows.append({
                        "module": mod_name,
                        "path": canon,
                        "cpath": cpath,
                        "pname": pname,
                        "base": str(pv.value),
                        "variants": {},
                    })
            self._collect_non_overridden(mod_name, getattr(cont, "sub_containers", None) or [], cpath, seen_keys, out_rows)

    def _render_rows(self) -> None:
        headers = ["Module", "Path", "Base Value"] + list(self._variants)
        self.tree.setHeaderLabels(headers)
        header = self.tree.header()
        header.setSectionResizeMode(QHeaderView.Interactive)
        if len(headers) > 1:
            header.setSectionResizeMode(1, QHeaderView.Stretch)

        self.tree.clear()
        mod_filter = self.module_combo.currentText()
        kw = self.filter_input.text().strip().lower()
        shown = 0

        for r in self._rows:
            if mod_filter and mod_filter != "All Modules" and r["module"] != mod_filter:
                continue
            if kw:
                vtxt = " ".join(str(v) for v in r["variants"].values())
                hay = f"{r['module']} {r['path']} {r['base']} {vtxt}".lower()
                if kw not in hay:
                    continue
            cols = [r["module"], r["path"], r["base"]]
            for v in self._variants:
                cols.append(str(r["variants"][v]) if v in r["variants"] else "—")
            it = QTreeWidgetItem(cols)
            it.setData(0, Qt.UserRole, (r["cpath"], r["pname"]))
            bold_font = QFont()
            bold_font.setBold(True)
            for idx_v, v in enumerate(self._variants, start=3):
                if v in r["variants"]:
                    it.setFont(idx_v, bold_font)
                    it.setForeground(idx_v, QColor("#0969da"))
            self.tree.addTopLevelItem(it)
            shown += 1

        self.summary_label.setText(f"{len(self._variants)} variants · {shown} items")

    def _on_item_double_clicked(self, item: QTreeWidgetItem, _col: int) -> None:
        payload = item.data(0, Qt.UserRole)
        if isinstance(payload, tuple) and len(payload) == 2 and payload[0]:
            self.item_requested.emit(str(payload[0]), str(payload[1]))
