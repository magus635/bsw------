"""
Project Properties Dialog
Allows editing project metadata
"""
from pathlib import Path
from types import SimpleNamespace
from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QFormLayout,
    QLineEdit, QTextEdit, QDialogButtonBox, QLabel, QGroupBox,
    QWidget, QComboBox, QPushButton, QScrollArea, QAbstractItemView,
    QTabWidget, QTableWidget, QTableWidgetItem, QHeaderView, QMessageBox
)
from PySide6.QtCore import Qt, QUrl, QTimer
from PySide6.QtGui import QGuiApplication, QDesktopServices, QColor

from ...core.hardware.chip_completeness import INCOMPLETE_SUFFIX


class ProjectPropertiesDialog(QDialog):
    """Dialog for editing project properties"""
    
    def __init__(self, project, parent=None, apply_selectors=None, selector_mismatches=None):
        """
        Args:
            apply_selectors: callable(parent) previewing and writing the project chip's
                selector values ("Apply Chip Selectors"); returns a SelectorResult, or
                None when the user cancels the preview.  None hides the action.
            selector_mismatches: callable listing selector parameters configured
                differently from the project's chip
        """
        super().__init__(parent)
        self.project = project
        self._apply_selectors = apply_selectors
        self._selector_mismatches = selector_mismatches or (lambda: [])
        self.setWindowTitle("Project Properties")
        self.resize(680, 620)
        self.setMinimumWidth(560)
        self.setMinimumHeight(480)
        
        self._setup_ui()
        self._load_data()
    
    def _setup_ui(self):
        """Setup UI"""
        layout = QVBoxLayout(self)
        layout.setContentsMargins(14, 14, 14, 14)
        layout.setSpacing(10)
        
        self.tabs = QTabWidget()
        layout.addWidget(self.tabs)
        
        # --- General Tab ---
        general_tab = QWidget()
        general_tab_layout = QVBoxLayout(general_tab)
        general_tab_layout.setContentsMargins(12, 12, 12, 12)
        general_tab_layout.setSpacing(12)
        
        # General info group
        general_group = QGroupBox("General Information")
        general_layout = QFormLayout(general_group)
        general_layout.setLabelAlignment(Qt.AlignRight)
        general_layout.setFieldGrowthPolicy(QFormLayout.ExpandingFieldsGrow)
        general_layout.setHorizontalSpacing(10)
        general_layout.setVerticalSpacing(8)
        
        self.name_edit = QLineEdit()
        general_layout.addRow("Project Name:", self.name_edit)
        
        self.version_edit = QLineEdit()
        general_layout.addRow("Version:", self.version_edit)
        
        self.author_edit = QLineEdit()
        general_layout.addRow("Author:", self.author_edit)
        
        general_tab_layout.addWidget(general_group)
        
        # Metadata group (read-only)
        meta_group = QGroupBox("Metadata")
        meta_layout = QFormLayout(meta_group)
        meta_layout.setLabelAlignment(Qt.AlignRight)
        meta_layout.setFieldGrowthPolicy(QFormLayout.ExpandingFieldsGrow)
        meta_layout.setHorizontalSpacing(10)
        meta_layout.setVerticalSpacing(8)
        
        self.created_label = QLabel()
        meta_layout.addRow("Created:", self.created_label)
        
        # Location row with path display, copy, and open folder buttons
        path_container = QWidget()
        path_layout = QHBoxLayout(path_container)
        path_layout.setContentsMargins(0, 0, 0, 0)
        path_layout.setSpacing(6)
        
        self.path_edit = QLineEdit()
        self.path_edit.setReadOnly(True)
        self.path_label = self.path_edit  # Backward-compatibility alias
        
        self.copy_path_btn = QPushButton("Copy")
        self.copy_path_btn.setToolTip("Copy path to clipboard")
        self.copy_path_btn.clicked.connect(self._copy_path)
        
        self.open_folder_btn = QPushButton("Open Folder")
        self.open_folder_btn.setToolTip("Open containing folder in file manager")
        self.open_folder_btn.clicked.connect(self._open_folder)
        
        path_layout.addWidget(self.path_edit)
        path_layout.addWidget(self.copy_path_btn)
        path_layout.addWidget(self.open_folder_btn)
        meta_layout.addRow("Location:", path_container)
        
        # Modules row with count label and wrapped multi-line text edit
        modules_container = QWidget()
        modules_layout = QVBoxLayout(modules_container)
        modules_layout.setContentsMargins(0, 0, 0, 0)
        modules_layout.setSpacing(4)
        
        self.modules_label = QLabel()
        self.modules_label.setStyleSheet("color: #666; font-size: 11px;")
        modules_layout.addWidget(self.modules_label)
        
        self.modules_text = QTextEdit()
        self.modules_text.setReadOnly(True)
        self.modules_text.setMinimumHeight(65)
        self.modules_text.setMaximumHeight(90)
        self.modules_text.setPlaceholderText("No modules configured")
        modules_layout.addWidget(self.modules_text)
        
        meta_layout.addRow("Modules:", modules_container)
        
        general_tab_layout.addWidget(meta_group)
        
        # Chip Selection group
        chip_group = QGroupBox("ECU/Chip Selection")
        chip_layout = QHBoxLayout()
        chip_layout.setContentsMargins(10, 10, 10, 10)
        chip_layout.setSpacing(8)
        
        chip_label = QLabel("Target ECU / Chip:")
        chip_layout.addWidget(chip_label)
        
        self.chip_combo = QComboBox()
        self.chip_combo.setMinimumWidth(220)
        chip_layout.addWidget(self.chip_combo)
        
        self.refresh_chips_btn = QPushButton("Refresh")
        self.refresh_chips_btn.clicked.connect(self._refresh_chips)
        chip_layout.addWidget(self.refresh_chips_btn)
        
        chip_layout.addStretch()

        # Where the chip's ECU resources come from, and the two explicit actions
        chip_outer = QVBoxLayout(chip_group)
        chip_outer.addLayout(chip_layout)
        self.chip_source_label = QLabel()
        self.chip_source_label.setWordWrap(True)
        chip_outer.addWidget(self.chip_source_label)
        # Incomplete chip data is only shown; the chip can still be applied
        self.completeness_label = QLabel()
        self.completeness_label.setWordWrap(True)
        self.completeness_label.setStyleSheet("color: #B35C00;")
        self.completeness_label.setVisible(False)
        chip_outer.addWidget(self.completeness_label)
        repair_row = QHBoxLayout()
        self.repair_chip_btn = QPushButton("修复…")
        self.repair_chip_btn.setToolTip("在芯片修复向导中修复芯片库里的这颗芯片")
        self.repair_chip_btn.setVisible(False)
        self.repair_chip_btn.clicked.connect(self._repair_chip)
        repair_row.addWidget(self.repair_chip_btn)
        repair_row.addStretch()
        chip_outer.addLayout(repair_row)
        chip_actions = QHBoxLayout()
        self.adopt_chip_btn = QPushButton("Save Chip to Project")
        self.adopt_chip_btn.setToolTip(
            "Keep a copy of the chip definition in the project's chips/ folder, "
            "so the project no longer depends on the chip library")
        self.adopt_chip_btn.clicked.connect(self._adopt_chip)
        chip_actions.addWidget(self.adopt_chip_btn)
        self.update_chip_btn = QPushButton("Update from Library")
        self.update_chip_btn.setToolTip(
            "Replace the project's copy of the chip with the library's current version")
        self.update_chip_btn.clicked.connect(self._update_chip_from_library)
        chip_actions.addWidget(self.update_chip_btn)
        self.apply_selectors_btn = QPushButton("Apply Chip Selectors")
        self.apply_selectors_btn.setToolTip(
            "Set the modules' chip selector parameters (e.g. ResourceSubderivative, "
            "OsResourceSubderivative) to the values the project's chip declares")
        self.apply_selectors_btn.clicked.connect(self._apply_chip_selectors)
        self.apply_selectors_btn.setVisible(self._apply_selectors is not None)
        chip_actions.addWidget(self.apply_selectors_btn)
        chip_actions.addStretch()
        chip_outer.addLayout(chip_actions)
        self.selector_label = QLabel()
        self.selector_label.setWordWrap(True)
        self.selector_label.setStyleSheet("color: #B35C00;")
        chip_outer.addWidget(self.selector_label)
        self.chip_combo.currentIndexChanged.connect(self._refresh_chip_status)
        general_tab_layout.addWidget(chip_group)
        
        # Description group
        desc_group = QGroupBox("Description")
        desc_layout = QVBoxLayout(desc_group)
        desc_layout.setContentsMargins(10, 10, 10, 10)
        
        self.description_edit = QTextEdit()
        self.description_edit.setPlaceholderText("Enter project description...")
        self.description_edit.setMinimumHeight(60)
        self.description_edit.setMaximumHeight(85)
        desc_layout.addWidget(self.description_edit)
        
        general_tab_layout.addWidget(desc_group)
        
        # Stretch at bottom of scrollable general tab to prevent awkward spacing
        general_tab_layout.addStretch()
        
        # Wrap general tab in QScrollArea
        general_scroll = QScrollArea()
        general_scroll.setWidgetResizable(True)
        general_scroll.setFrameShape(QScrollArea.NoFrame)
        general_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        general_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        general_scroll.setWidget(general_tab)
        
        self.tabs.addTab(general_scroll, "General")
        
        # --- Templates Tab ---
        templates_tab = QWidget()
        templates_layout = QVBoxLayout(templates_tab)
        templates_layout.setContentsMargins(12, 12, 12, 12)
        
        self.templates_table = QTableWidget()
        self.templates_table.setColumnCount(4)
        self.templates_table.setHorizontalHeaderLabels(["Module", "Template Type", "Engine", "Source Path"])
        self.templates_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeToContents)
        self.templates_table.horizontalHeader().setSectionResizeMode(3, QHeaderView.Stretch)
        self.templates_table.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.templates_table.setAlternatingRowColors(True)
        self.templates_table.setSelectionBehavior(QAbstractItemView.SelectRows)
        templates_layout.addWidget(self.templates_table)
        
        self.tabs.addTab(templates_tab, "Templates")
        
        # Buttons
        buttons = QDialogButtonBox(
            QDialogButtonBox.Ok | QDialogButtonBox.Cancel
        )
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)
        layout.addWidget(buttons)
    
    def _load_data(self):
        """Load project data into form"""
        self.name_edit.setText(getattr(self.project, 'name', '') or '')
        self.version_edit.setText(getattr(self.project, 'version', '1.0.0') or '1.0.0')
        self.author_edit.setText(getattr(self.project, 'author', '') or '')
        self.description_edit.setPlainText(getattr(self.project, 'description', '') or '')
        
        # Metadata (read-only)
        created = getattr(self.project, 'created_date', 'Unknown') or 'Unknown'
        if 'T' in str(created):
            parts = str(created).split('T')
            created = parts[0] + ' ' + parts[1][:8]
        self.created_label.setText(str(created))
        
        module_managers = getattr(self.project, 'module_managers', {}) or {}
        module_entries = getattr(self.project, 'module_entries', {}) or {}
        module_count = len(module_managers)
        sorted_modules = sorted(module_managers.keys())
        self.modules_label.setText(f"{module_count} modules configured:")
        if sorted_modules:
            module_lines = []
            for mod_name in sorted_modules:
                mgr = module_managers[mod_name]
                entry = module_entries.get(mod_name)
                def_path = (
                    (entry.definition if entry is not None and getattr(entry, 'definition', None) else None)
                    or getattr(getattr(mgr, 'module_def', None), 'ar_path', None)
                    or getattr(getattr(mgr, 'module_def', None), 'definition_ref', None)
                    or getattr(getattr(mgr, 'configuration', None), 'definition_ref', None)
                    or ""
                )
                module_lines.append(f"{mod_name}  ({def_path})" if def_path else mod_name)
            self.modules_text.setPlainText('\n'.join(module_lines))
        else:
            self.modules_text.setPlainText("No modules configured")
        
        if self.project.path:
            folder_path = str(self.project.path.parent)
            self.path_edit.setText(folder_path)
            self.path_edit.setCursorPosition(0)
            self.path_edit.setToolTip(folder_path)
            self.copy_path_btn.setEnabled(True)
            self.open_folder_btn.setEnabled(True)
        else:
            self.path_edit.setText("Not saved")
            self.path_edit.setToolTip("")
            self.copy_path_btn.setEnabled(False)
            self.open_folder_btn.setEnabled(False)
        
        # Load chip selection
        self._populate_chip_combo()
            
        self._refresh_chip_status()

        # --- Populate Templates Table ---
        from ...generator.generator import CodeGenerator
        
        from ...core import project_paths

        project_root = None
        if self.project.path:
            project_root = project_paths.project_root(self.project)

        self.templates_table.setRowCount(0)
        
        for module_name, manager in module_managers.items():
            if not manager or not getattr(manager, 'configuration', None):
                continue
                
            overlay_root, package_template_dir = project_paths.template_sources(
                self.project, module_name)
            pkg_dir_name = project_paths.package_dir_name(self.project, module_name)
            generator = CodeGenerator(
                manager.module_def,
                manager.configuration,
                project_template_dir=overlay_root if overlay_root and overlay_root.exists() else None,
                package_template_dir=package_template_dir,
                ecu_resources=self.project.ecu_resources or None,
                project_root=project_root,
                package_dir_name=pkg_dir_name,
            )
            
            infos = generator.get_template_info(module_name)
            for info in infos:
                row = self.templates_table.rowCount()
                self.templates_table.insertRow(row)
                
                self.templates_table.setItem(row, 0, QTableWidgetItem(module_name))
                self.templates_table.setItem(row, 1, QTableWidgetItem(info['type']))
                
                engine_item = QTableWidgetItem(info['engine'])
                if info['engine'] == "EB":
                    engine_item.setForeground(QColor("#0066CC"))  # Blue for EB
                self.templates_table.setItem(row, 2, engine_item)
                
                source_item = QTableWidgetItem(info['path'])
                if "Fallback" in info['path']:
                    source_item.setForeground(QColor("#888888"))
                self.templates_table.setItem(row, 3, source_item)
    
    def _populate_chip_combo(self):
        """Populate chip selection combo box"""
        self.chip_combo.clear()
        self.chip_combo.addItem("(Auto-detect / All)", None)
        
        # Chips from the project's own chips/ folder, the chip library and the
        # resource .properties file names of the project
        from ...core.hardware.ecu_resource_resolver import available_chip_names

        try:
            names = available_chip_names(self.project)
        except Exception:  # noqa: BLE001 - the list is best-effort
            names = sorted(getattr(self.project, 'available_chips', []) or [])
        self._incomplete = self._completeness_of(names)
        for chip in names:
            label = chip + INCOMPLETE_SUFFIX if chip in self._incomplete else chip
            self.chip_combo.addItem(label, chip)
        
        # Set current selection
        current = getattr(self.project, 'selected_chip', None)
        if current:
            idx = self.chip_combo.findData(current)
            if idx >= 0:
                self.chip_combo.setCurrentIndex(idx)
    
    def _refresh_chips(self):
        """Refresh available chips from project"""
        if hasattr(self.project, 'discover_available_chips'):
            self.project.discover_available_chips()
        self._populate_chip_combo()
        self._refresh_chip_status()

    def _completeness_of(self, names):
        """Chip name -> completeness items, for the chips with incomplete data."""
        from ...core.hardware.chip_completeness import check_chip, plugin_entries
        from ...core.hardware.ecu_resource_resolver import chip_for_project

        try:
            entries = plugin_entries(self.project)
            result = {}
            for name in names:
                probe = SimpleNamespace(path=self.project.path, selected_chip=name,
                                        chip_database=getattr(self.project, 'chip_database', None))
                items = check_chip(chip_for_project(probe, probe.chip_database)[1],
                                   self.project, entries)
                if items:
                    result[name] = items
            return result
        except Exception:  # noqa: BLE001 - the marker is informational only
            return {}

    def _source_of(self, chip_name):
        """Where chip_name's resources would come from for this project."""
        from ...core.hardware.ecu_resource_resolver import chip_for_project

        probe = SimpleNamespace(path=self.project.path, selected_chip=chip_name,
                                chip_database=getattr(self.project, 'chip_database', None))
        return chip_for_project(probe, probe.chip_database)[0]

    def _chip_library(self):
        from ...core.hardware.chip_database import get_default_chip_database

        return getattr(self.project, 'chip_database', None) or get_default_chip_database()

    def _repair_chip(self):
        """Repair the chosen chip of the library in the repair wizard, then refresh the markers."""
        from ..wizards.chip_repair_wizard import ChipRepairWizard, project_copy_notice

        chosen = self.chip_combo.currentData()
        database = self._chip_library()
        wizard = ChipRepairWizard(database, chosen, self.project, parent=self)
        repaired = []
        wizard.chip_repaired.connect(repaired.append)
        wizard.exec()
        if not repaired:
            return
        self._populate_chip_combo()
        index = self.chip_combo.findData(chosen)
        if index >= 0:
            self.chip_combo.setCurrentIndex(index)
        self._refresh_chip_status()
        notice = project_copy_notice(self.project, database, repaired[0])
        if notice:
            QMessageBox.information(self, "芯片已修复", notice)

    def _refresh_chip_status(self, *_):
        """Show the source of the chip data and enable the matching action."""
        from ...core.hardware.project_chip_store import (
            SOURCE_LIBRARY, SOURCE_NONE, SOURCE_PROJECT,
        )

        chosen = self.chip_combo.currentData()
        applied = getattr(self.project, 'selected_chip', None)
        source = self._source_of(chosen)
        texts = {
            SOURCE_NONE: "No chip selected.",
            SOURCE_PROJECT: f"Chip data: project copy chips/{chosen}.yaml (saved in the project).",
            SOURCE_LIBRARY: "Chip data: chip library - the project has no copy of its own yet. "
                            "Use 'Save Chip to Project' to keep one.",
        }
        text = texts.get(
            source, "No chip YAML found; only the project's .properties files apply. "
                    "'Save Chip to Project' can build one from them.")
        pending = chosen != applied
        if pending and chosen:
            text += "  Press OK to apply the new chip first."
        self.chip_source_label.setText(text)
        items = getattr(self, '_incomplete', {}).get(chosen, [])
        self.completeness_label.setText(
            f"{chosen} 的芯片资料不完整（仍可选择和生成）：\n"
            + "\n".join(f"- {item.text}" for item in items) if items else "")
        self.completeness_label.setVisible(bool(items))
        # Repairs go to the chip library; a chip only in the project's .properties has nothing to repair
        self.repair_chip_btn.setVisible(bool(items) and self._chip_library().get_chip(chosen) is not None)
        has_location = bool(getattr(self.project, 'path', None))
        self.adopt_chip_btn.setEnabled(
            has_location and not pending and source not in (SOURCE_NONE, SOURCE_PROJECT))
        self.update_chip_btn.setEnabled(
            has_location and not pending and source == SOURCE_PROJECT
            and self.project._chip_library().get_chip(chosen) is not None)

        # Selectors of the applied chip (a newly chosen chip writes them on OK)
        mismatches = [] if pending else self._selector_mismatches()
        self.selector_label.setText(
            "Chip selector parameters differ from the chip:\n" + "\n".join(mismatches)
            if mismatches else "")
        self.selector_label.setVisible(bool(mismatches))
        self.apply_selectors_btn.setEnabled(bool(mismatches))

    def _apply_chip_selectors(self):
        result = self._apply_selectors(self)     # previews first; None when cancelled
        if result is not None:
            lines = [f"{key}：{'（未设置）' if old is None else old} → {new}"
                     for key, old, new in result.changed]
            lines += [f"{key} 未写入：{reason}" for key, reason in result.skipped]
            locked = sorted(getattr(result, "locked", None) or [])
            if locked:
                lines.append("预配置（PRE）已锁定，如需修改请先在参数面板中右键“解锁此参数”："
                             + ", ".join(locked))
            QMessageBox.information(self, "写入芯片选择器",
                                    "已写入：\n" + "\n".join(lines) if lines else "没有需要修改的值。")
        self._refresh_chip_status()

    def _adopt_chip(self):
        try:
            path = self.project.adopt_selected_chip()
        except ValueError as e:
            QMessageBox.warning(self, "Save Chip to Project", str(e))
            return
        QMessageBox.information(self, "Save Chip to Project", f"Saved: {path}")
        self._refresh_chip_status()

    def _update_chip_from_library(self):
        lines, total = self.project.chip_update_differences()
        if lines:
            detail = "\n".join(lines)
            if total > len(lines):
                detail += f"\n... and {total - len(lines)} more"
        else:
            detail = "No difference in metadata, memory regions, or ECU resources (other fields such as ports/peripherals may differ)."
        reply = QMessageBox.question(
            self, "Update from Library",
            f"Replace the project's copy of {self.project.selected_chip} with the "
            f"library's version?\n\n{detail}",
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        if reply != QMessageBox.Yes:
            return
        try:
            self.project.update_chip_from_library()
        except ValueError as e:
            QMessageBox.warning(self, "Update from Library", str(e))
            return
        self._refresh_chip_status()
    
    def _copy_path(self):
        """Copy project path to clipboard"""
        path = self.path_edit.text()
        if path and path != "Not saved":
            QGuiApplication.clipboard().setText(path)
            self.copy_path_btn.setText("Copied!")
            QTimer.singleShot(1500, lambda: self.copy_path_btn.setText("Copy"))
    
    def _open_folder(self):
        """Open containing folder in system file manager"""
        if self.project and getattr(self.project, 'path', None):
            folder = self.project.path.parent
            if folder.exists():
                QDesktopServices.openUrl(QUrl.fromLocalFile(str(folder)))
    
    def get_data(self):
        """Get updated project data"""
        return {
            'name': self.name_edit.text(),
            'version': self.version_edit.text(),
            'author': self.author_edit.text(),
            'description': self.description_edit.toPlainText(),
            'selected_chip': self.chip_combo.currentData()
        }
