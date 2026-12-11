"""11-domain AUTOSAR Configuration Editors navigator inspired by DaVinci Configurator Classic."""

from typing import Dict, List, Optional, Tuple

from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QLineEdit,
    QTreeWidget,
    QTreeWidgetItem,
    QVBoxLayout,
    QWidget,
)


# Canonical 11 AUTOSAR BSW domains, matching DaVinci Configurator Classic structure
AUTOSAR_DOMAINS: Tuple[Dict[str, object], ...] = (
    {
        "id": "BaseServices",
        "name": "BaseServices",
        "modules": {"Mcu", "Gpt", "Det", "RamTst", "Port", "Dio", "Icu", "Pwm", "Spi", "Adc", "Wdg", "Dma", "Sent"},
        "editors": [
            ("ECUC Tree / Module View", "basic_editor", 0),
            ("System Services (DET / Platform)", "system_services", 4),
        ],
    },
    {
        "id": "Communication",
        "name": "Communication",
        "modules": {"Com", "PduR", "Can", "CanIf", "CanTp", "CanTrcv", "IpduM", "SecOC", "Eth", "EthIf", "SoAd", "Lin", "LinIf", "EcuC"},
        "editors": [
            ("Communication Workbench (Channels / PDUs / Signals)", "communication", 0),
            ("PDUs & Routing (PduR)", "communication", 3),
            ("Signals & DBC Matrix", "communication", 2),
        ],
    },
    {
        "id": "NetworkManagement",
        "name": "NetworkManagement",
        "modules": {"ComM", "Nm", "CanNm", "CanSM", "EthSM", "LinSM", "UdpNm"},
        "editors": [
            ("CanSM / CanNm / ComM / PNC", "communication", 7),
        ],
    },
    {
        "id": "Diagnostics",
        "name": "Diagnostics",
        "modules": {"Dem", "Dcm", "J1939Dcm", "FiM", "Dlt"},
        "editors": [
            ("Diagnostic Chain (Dcm + CanTp)", "system_services", 3),
        ],
    },
    {
        "id": "IO",
        "name": "IO",
        "modules": {"IoHwAb", "IoHwAbstraction"},
        "editors": [
            ("Hardware Pin & Peripheral Mapping", "hw_mapping", 0),
        ],
    },
    {
        "id": "Memory",
        "name": "Memory",
        "modules": {"NvM", "Fee", "Ea", "Fls", "Eep", "MemIf", "MemMap"},
        "editors": [
            ("Memory Map & Layout Workbench", "memmap", 0),
        ],
    },
    {
        "id": "ModeManagement",
        "name": "ModeManagement",
        "modules": {"EcuM", "BswM", "WdgIf", "WdgM", "Issm"},
        "editors": [
            ("ECU Management (EcuM)", "system_services", 0),
            ("BSW Mode Management (BswM)", "system_services", 1),
        ],
    },
    {
        "id": "RuntimeSystem",
        "name": "RuntimeSystem",
        "modules": {"Os", "Rte", "SchM", "vBaseEnv", "vLinkGen", "vBRS", "vSet"},
        "editors": [
            ("OS Configuration (Tasks / Alarms)", "system_services", 2),
            ("ECU Software Components (SWC)", "rte_workbench", 0),
            ("BSW Behavior & ExclusiveAreas (SchM)", "rte_workbench", 1),
            ("Task Mapping & Scheduling", "rte_workbench", 2),
            ("Batch Mapping & Service Assistants", "rte_workbench", 3),
            ("RTE Generate, Inputs & Diagnostics", "rte_workbench", 4),
            ("Memory Mapping (RTE / LinkGen)", "memmap", 0),
        ],
    },
    {
        "id": "Security",
        "name": "Security",
        "modules": {"Csm", "CryIf", "Crypto", "KeyM"},
        "editors": [
            ("Security & SecOC Configuration", "communication", 8),
        ],
    },
    {
        "id": "Timing",
        "name": "Timing",
        "modules": {"StbM", "EthTSyn", "CanTSyn"},
        "editors": [],
    },
    {
        "id": "MeasurementCalibration",
        "name": "MeasurementCalibration",
        "modules": {"Rtm", "Xcp", "Arti"},
        "editors": [],
    },
)


def domain_for_module(module_name: str) -> str:
    """Return the canonical DaVinci domain name for a BSW module name."""
    if not module_name:
        return "Other"
    norm = module_name.strip()
    lower = norm.lower()
    for dom in AUTOSAR_DOMAINS:
        mods = dom["modules"]
        if norm in mods or any(m.lower() == lower for m in mods):
            return str(dom["name"])
    # Prefix heuristics for variant MCAL/BSW names (e.g., Can_30_Mcan, Crypto_17_...)
    prefix = norm.split("_", 1)[0].lower()
    for dom in AUTOSAR_DOMAINS:
        if any(m.lower() == prefix for m in dom["modules"]):
            return str(dom["name"])
    return "Other"


class DomainNavigatorWidget(QWidget):
    """Left-pane navigator organized by the 11 AUTOSAR Configuration Domains."""

    module_selected = Signal(str)           # module_name
    editor_requested = Signal(str, int)     # editor_id, tab_index

    def __init__(self, parent: Optional[QWidget] = None) -> None:
        super().__init__(parent)
        self._loaded_modules: List[str] = []
        self._setup_ui()
        self.refresh(None, None)

    def _setup_ui(self) -> None:
        layout = QVBoxLayout(self)
        layout.setContentsMargins(4, 4, 4, 4)
        layout.setSpacing(4)

        self.filter_input = QLineEdit()
        self.filter_input.setPlaceholderText("Filter 11 domains / editors / modules...")
        self.filter_input.setClearButtonEnabled(True)
        self.filter_input.textChanged.connect(self._render_tree)
        layout.addWidget(self.filter_input)

        self.tree = QTreeWidget()
        self.tree.setHeaderHidden(True)
        self.tree.setAlternatingRowColors(True)
        self.tree.itemActivated.connect(self._on_item_activated)
        self.tree.itemClicked.connect(self._on_item_clicked)
        layout.addWidget(self.tree)

    def refresh(self, project=None, config_manager=None) -> None:
        """Update loaded module badges from the active project or single module."""
        loaded: List[str] = []
        if project is not None and getattr(project, "module_managers", None):
            loaded = sorted(project.module_managers.keys())
        elif config_manager is not None and getattr(config_manager, "module_def", None) is not None:
            name = getattr(config_manager.module_def, "short_name", None)
            if name:
                loaded = [name]
        self._loaded_modules = loaded
        self._render_tree()

    def _render_tree(self) -> None:
        self.tree.clear()
        kw = self.filter_input.text().strip().lower()

        dom_to_loaded: Dict[str, List[str]] = {str(d["name"]): [] for d in AUTOSAR_DOMAINS}
        dom_to_loaded["Other"] = []
        for mod in self._loaded_modules:
            dom_name = domain_for_module(mod)
            dom_to_loaded.setdefault(dom_name, []).append(mod)

        # Core engineering editors node at top
        core_items = [
            ("🌳 Basic Editor (ECUC Tree)", "basic_editor", 0),
            ("⚙ Project Settings", "project_settings", 0),
            ("📥 Input Files", "input_files", 0),
            ("🔄 Project Update (同步与合并)", "project_update", 0),
        ]
        matching_core = [c for c in core_items if not kw or kw in c[0].lower() or "core" in kw]
        if matching_core:
            core_root = QTreeWidgetItem(["Core Project Editors"])
            font = core_root.font(0)
            font.setBold(True)
            core_root.setFont(0, font)
            self.tree.addTopLevelItem(core_root)
            for label, ed_id, tab_idx in matching_core:
                it = QTreeWidgetItem([label])
                it.setData(0, Qt.UserRole, ("editor", ed_id, tab_idx))
                core_root.addChild(it)
            core_root.setExpanded(True)

        for dom in AUTOSAR_DOMAINS:
            dom_name = str(dom["name"])
            loaded_mods = dom_to_loaded.get(dom_name, [])
            editors = list(dom["editors"])

            dom_match = not kw or kw in dom_name.lower()
            matched_editors = [e for e in editors if dom_match or kw in e[0].lower()]
            matched_mods = [m for m in loaded_mods if dom_match or kw in m.lower()]

            if kw and not (dom_match or matched_editors or matched_mods):
                continue

            badge = f" [{len(loaded_mods)}]" if loaded_mods else ""
            dom_item = QTreeWidgetItem([f"{dom_name}{badge}"])
            font = dom_item.font(0)
            font.setBold(True)
            dom_item.setFont(0, font)
            self.tree.addTopLevelItem(dom_item)

            for mod in matched_mods:
                m_item = QTreeWidgetItem([f"📦 {mod}"])
                m_item.setData(0, Qt.UserRole, ("module", mod, 0))
                dom_item.addChild(m_item)

            for ed_label, ed_id, tab_idx in matched_editors:
                e_item = QTreeWidgetItem([f"🧩 {ed_label}"])
                e_item.setData(0, Qt.UserRole, ("editor", ed_id, tab_idx))
                dom_item.addChild(e_item)

            dom_item.setExpanded(bool(kw or loaded_mods))

        other_mods = [m for m in dom_to_loaded.get("Other", []) if not kw or kw in m.lower() or "other" in kw]
        if other_mods:
            other_item = QTreeWidgetItem([f"Other Modules [{len(other_mods)}]"])
            font = other_item.font(0)
            font.setBold(True)
            other_item.setFont(0, font)
            self.tree.addTopLevelItem(other_item)
            for mod in other_mods:
                m_item = QTreeWidgetItem([f"📦 {mod}"])
                m_item.setData(0, Qt.UserRole, ("module", mod, 0))
                other_item.addChild(m_item)
            other_item.setExpanded(True)

    def _dispatch_item(self, item: QTreeWidgetItem) -> None:
        if item is None:
            return
        payload = item.data(0, Qt.UserRole)
        if not isinstance(payload, tuple) or len(payload) != 3:
            return
        kind, target, tab_idx = payload
        if kind == "module":
            self.module_selected.emit(target)
        elif kind == "editor":
            self.editor_requested.emit(target, int(tab_idx))

    def _on_item_clicked(self, item: QTreeWidgetItem, _col: int) -> None:
        # Single click dispatches module jumps; double-click/activate or click dispatches editors
        payload = item.data(0, Qt.UserRole)
        if isinstance(payload, tuple) and payload[0] == "module":
            self._dispatch_item(item)

    def _on_item_activated(self, item: QTreeWidgetItem, _col: int) -> None:
        self._dispatch_item(item)
