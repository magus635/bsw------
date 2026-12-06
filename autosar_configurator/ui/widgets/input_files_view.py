"""Input Files core editor view listing project ARXML / DBC / Baseline / Linker inputs."""

from pathlib import Path
from typing import Dict, List, Optional, Set

from PySide6.QtCore import Qt, Signal
from PySide6.QtGui import QColor, QGuiApplication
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


class InputFilesView(QWidget):
    """Central editor tab summarizing all input files and search paths of a project."""

    rescan_requested = Signal()
    project_update_requested = Signal()

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._rows: List[Dict[str, str]] = []
        self._setup_ui()

    def _setup_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(6, 6, 6, 6)
        layout.setSpacing(6)

        toolbar = QFrame()
        toolbar.setObjectName("InputFilesToolbar")
        tb = QHBoxLayout(toolbar)
        tb.setContentsMargins(4, 2, 4, 2)
        tb.setSpacing(6)

        self.summary_label = QLabel("No project loaded")
        tb.addWidget(self.summary_label)

        self.filter_input = QLineEdit()
        self.filter_input.setPlaceholderText("Filter input files by module, category, or path...")
        self.filter_input.setClearButtonEnabled(True)
        self.filter_input.textChanged.connect(self._render_rows)
        tb.addWidget(self.filter_input, 1)

        self.copy_path_btn = QPushButton("Copy Path")
        self.copy_path_btn.clicked.connect(self._copy_selected_path)
        tb.addWidget(self.copy_path_btn)

        self.rescan_btn = QPushButton("🔍 重新扫描输入")
        self.rescan_btn.setToolTip("重新扫描 system/ SWC、InternalBehavior 与通信输入文件")
        self.rescan_btn.clicked.connect(self._on_rescan_clicked)
        tb.addWidget(self.rescan_btn)

        self.project_update_btn = QPushButton("🔄 Project Update...")
        self.project_update_btn.setToolTip("启动 DaVinci Stage-1 引导式工程输入更新与三路合并流水线")
        self.project_update_btn.clicked.connect(self.project_update_requested.emit)
        self.project_update_btn.setEnabled(False)
        tb.addWidget(self.project_update_btn)

        self.refresh_btn = QPushButton("Refresh")
        self.refresh_btn.clicked.connect(self.refresh)
        tb.addWidget(self.refresh_btn)

        layout.addWidget(toolbar)

        self.tree = QTreeWidget()
        self.tree.setHeaderLabels(["Item / Category", "Module", "Path", "Status"])
        self.tree.setRootIsDecorated(True)
        self.tree.setAlternatingRowColors(True)

        header = self.tree.header()
        header.setSectionResizeMode(0, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.Stretch)
        header.setSectionResizeMode(3, QHeaderView.ResizeToContents)

        layout.addWidget(self.tree)
        self._project = None
        self._config_manager = None

    def set_project(self, project=None, config_manager=None) -> None:
        """Bind a WorkspaceProject (or single ConfigurationManager) and populate rows."""
        self._project = project
        self._config_manager = config_manager
        if hasattr(self, "project_update_btn"):
            self.project_update_btn.setEnabled(project is not None)
        self.refresh()

    def refresh(self) -> None:
        """Rebuild the input file inventory from the bound project or manager."""
        rows: List[Dict[str, str]] = []
        project = self._project
        mgr = self._config_manager

        if project is not None:
            proj_path = getattr(project, "path", None)
            if proj_path:
                rows.append(self._make_row("Project File (.dpa)", "-", str(proj_path)))
            eb_root = getattr(project, "eb_source_root", None)
            if eb_root:
                rows.append(self._make_row("EB Source Root", "-", str(eb_root)))

            for sp in getattr(project, "def_search_paths", None) or []:
                rows.append(self._make_row("Definition Search Path", "-", str(sp)))

            for mod_name, def_path in sorted((getattr(project, "module_defs", None) or {}).items()):
                rows.append(self._make_row("BSWMD / XDM Definition", mod_name, str(def_path)))

            for mod_name, pkg in sorted((getattr(project, "packages", None) or {}).items()):
                manifest = getattr(pkg, "manifest", None)
                pkg_root = getattr(pkg, "root", None) or getattr(manifest, "root", None)
                if pkg_root:
                    rows.append(self._make_row("Module Package", mod_name, str(pkg_root)))

            for mod_name, mod_mgr in sorted((getattr(project, "module_managers", None) or {}).items()):
                cfg_path = (
                    getattr(mod_mgr, "config_file", None)
                    or getattr(mod_mgr, "value_file", None)
                    or getattr(getattr(mod_mgr, "configuration", None), "source_file", None)
                )
                if cfg_path:
                    rows.append(self._make_row("ECUC Configuration", mod_name, str(cfg_path)))

            for mod_name, entry in sorted((getattr(project, "module_entries", None) or {}).items()):
                val_file = getattr(entry, "value_file", None) or getattr(entry, "config_file", None)
                if val_file:
                    rows.append(self._make_row("Module Entry Value", mod_name, str(val_file)))

            for mod_name, baseline in sorted((getattr(project, "baselines", None) or {}).items()):
                for attr, label in (("pre_files", "Pre-Config Baseline"), ("rec_files", "Recommended Baseline")):
                    for fp in getattr(baseline, attr, None) or []:
                        rows.append(self._make_row(label, mod_name, str(fp)))

            ext_idx = getattr(project, "external_models", None)
            ext_sources = getattr(ext_idx, "sources", None) or getattr(ext_idx, "files", None) or []
            if isinstance(ext_sources, dict):
                ext_iter = ext_sources.values()
            else:
                ext_iter = ext_sources
            for src in ext_iter:
                p = getattr(src, "path", src)
                if p:
                    rows.append(self._make_row("External Model (DBC/ARXML)", "-", str(p)))

            for lib in getattr(project, "module_libraries", None) or []:
                lib_path = getattr(lib, "path", lib)
                if lib_path:
                    rows.append(self._make_row("Module Library", "-", str(lib_path)))

            linker_file = getattr(project, "memmap_linker_file", None)
            if linker_file:
                rows.append(self._make_row("Linker File", "MemMap/Os", str(linker_file)))
            for d in getattr(project, "memmap_source_dirs", None) or []:
                rows.append(self._make_row("MemoryMap Source Dir", "MemMap", str(d)))
            for d in getattr(project, "memmap_header_dirs", None) or []:
                rows.append(self._make_row("MemoryMap Header Dir", "MemMap", str(d)))

            # Scan project system/ and Config/{System,Developer,ServiceComponents} inputs
            if proj_path:
                try:
                    proj_root = Path(proj_path).parent
                except OSError:
                    proj_root = None
                if proj_root is not None and proj_root.is_dir():
                    seen_paths: Set[str] = {r["path"] for r in rows}
                    scan_dirs = [
                        proj_root / "system",
                        proj_root / "Config/System",
                        proj_root / "Config/Developer",
                        proj_root / "Config/ServiceComponents",
                    ]
                    for sdir in scan_dirs:
                        if not sdir.is_dir():
                            continue
                        for fp in sorted(sdir.rglob("*")):
                            if not fp.is_file():
                                continue
                            fp_str = str(fp)
                            if fp_str in seen_paths:
                                continue
                            low_name = fp.name.lower()
                            if low_name.endswith("_ib_bswmd.arxml"):
                                rows.append(self._make_row("BSW InternalBehavior ARXML", fp.stem.split("_ib_bswmd")[0], fp_str))
                                seen_paths.add(fp_str)
                            elif low_name.endswith(".arxml"):
                                rows.append(self._make_row("SWC / System Extract ARXML", "-", fp_str))
                                seen_paths.add(fp_str)
                            elif low_name.endswith(".dbc"):
                                rows.append(self._make_row("DBC Communication Matrix", "Com/CanIf", fp_str))
                                seen_paths.add(fp_str)
                    for base_cand in (
                        proj_root / "comm_matrix_baseline.json",
                        proj_root / "baselines" / "comm_matrix_baseline.json",
                    ):
                        if base_cand.is_file() and str(base_cand) not in seen_paths:
                            rows.append(self._make_row("Communication Matrix Baseline", "Com/CanIf", str(base_cand)))
                            seen_paths.add(str(base_cand))

            proj_name = getattr(project, "name", "Project")
            self.summary_label.setText(f"{proj_name}: {len(rows)} input entries")
        elif mgr is not None:
            mod_name = getattr(getattr(mgr, "module_def", None), "short_name", None) or "Module"
            def_p = getattr(mgr, "def_file", None)
            val_p = getattr(mgr, "config_file", None) or getattr(mgr, "value_file", None)
            if def_p:
                rows.append(self._make_row("BSWMD / XDM Definition", mod_name, str(def_p)))
            if val_p:
                rows.append(self._make_row("ECUC Configuration", mod_name, str(val_p)))
            self.summary_label.setText(f"Single Module ({mod_name}): {len(rows)} input entries")
        else:
            self.summary_label.setText("No project loaded")

        self._rows = rows
        self._render_rows()

    @staticmethod
    def _make_row(category: str, module: str, path_str: str) -> Dict[str, str]:
        exists = False
        try:
            exists = Path(path_str).exists()
        except OSError:
            exists = False
        return {
            "category": category,
            "module": module,
            "path": path_str,
            "status": "✅ Exists" if exists else "⚠️ Missing",
        }

    def _render_rows(self) -> None:
        self.tree.clear()
        kw = self.filter_input.text().strip().lower()
        grouped: Dict[str, QTreeWidgetItem] = {}

        for row in self._rows:
            if kw:
                hay = f"{row['category']} {row['module']} {row['path']} {row['status']}".lower()
                if kw not in hay:
                    continue
            cat = row["category"]
            group_item = grouped.get(cat)
            if group_item is None:
                group_item = QTreeWidgetItem([cat, "", "", ""])
                font = group_item.font(0)
                font.setBold(True)
                group_item.setFont(0, font)
                self.tree.addTopLevelItem(group_item)
                group_item.setExpanded(True)
                grouped[cat] = group_item

            child = QTreeWidgetItem([cat, row["module"], row["path"], row["status"]])
            child.setData(2, Qt.UserRole, row["path"])
            if "Missing" in row["status"]:
                child.setForeground(3, QColor("#a65e00"))
            else:
                child.setForeground(3, QColor("#1b7f37"))
            group_item.addChild(child)

        for cat, group_item in grouped.items():
            group_item.setText(0, f"{cat} ({group_item.childCount()})")

    def _on_rescan_clicked(self) -> None:
        self.rescan_requested.emit()
        self.refresh()

    def _copy_selected_path(self) -> None:
        item = self.tree.currentItem()
        if item is None:
            return
        path_val = item.data(2, Qt.UserRole) or item.text(2)
        if path_val:
            cb = QGuiApplication.clipboard()
            if cb is not None:
                cb.setText(str(path_val))
