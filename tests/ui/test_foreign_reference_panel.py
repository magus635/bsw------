"""UI tests for read-only display of foreign & instance references in DaVinciConfigPanel."""

import pytest

PySide6 = pytest.importorskip("PySide6")
from PySide6.QtCore import Qt

from autosar_configurator.core.model import definition_refs as defrefs
from autosar_configurator.core.model.configuration_model import (
    EcucContainerValue,
    EcucReferenceValue,
)
from autosar_configurator.core.model.definition_model import (
    EcucContainerDef,
    EcucReferenceDef,
)
from autosar_configurator.ui.widgets.davinci_config_panel import DaVinciConfigPanel


def _build_container_def() -> EcucContainerDef:
    cdef = EcucContainerDef(
        short_name="RteSwComponentInstance",
        definition_ref="/AUTOSAR/EcucDefs/Rte/RteSwComponentInstance",
    )
    cdef.add_reference(EcucReferenceDef(
        short_name="UnsetForeignRef",
        reference_kind="FOREIGN",
        destination_ref="",
        destination_meta_class="BSW-IMPLEMENTATION",
        definition_ref="/AUTOSAR/EcucDefs/Rte/RteSwComponentInstance/UnsetForeignRef",
    ))
    cdef.add_reference(EcucReferenceDef(
        short_name="StoredInstanceRef",
        reference_kind="INSTANCE",
        destination_ref="",
        destination_meta_class="SW-COMPONENT-PROTOTYPE",
        destination_context=["ROOT-SW-COMPOSITION-PROTOTYPE"],
        definition_ref="/AUTOSAR/EcucDefs/Rte/RteSwComponentInstance/StoredInstanceRef",
    ))
    cdef.add_reference(EcucReferenceDef(
        short_name="MultiForeignRef",
        reference_kind="FOREIGN",
        destination_ref="",
        destination_meta_class="EXCLUSIVE-AREA",
        upper_multiplicity=-1,
        definition_ref="/AUTOSAR/EcucDefs/Rte/RteSwComponentInstance/MultiForeignRef",
    ))
    return cdef


def _build_instance() -> EcucContainerValue:
    inst = EcucContainerValue(
        short_name="MotorCtrl",
        definition_ref="/AUTOSAR/EcucDefs/Rte/RteSwComponentInstance",
    )
    inst.reference_values["StoredInstanceRef"] = EcucReferenceValue(
        definition_ref="/AUTOSAR/EcucDefs/Rte/RteSwComponentInstance/StoredInstanceRef",
        value_ref="/COM/COMPOSITIONTYPE/MotorCtrl",
        dest_type=defrefs.INSTANCE_REFERENCE_DEST,
        value_ref_dest="SW-COMPONENT-PROTOTYPE",
        context_element_refs=[("ROOT-SW-COMPOSITION-PROTOTYPE", "/COM/COMPOSITIONTYPE")],
        is_instance_reference=True,
    )
    for idx in range(2):
        inst.add_multi_reference_value(
            "MultiForeignRef",
            f"/Swc/MotorCtrl/IB/EA_{idx}",
            "/AUTOSAR/EcucDefs/Rte/RteSwComponentInstance/MultiForeignRef",
            idx,
            dest_type=defrefs.FOREIGN_REFERENCE_DEST,
            value_ref_dest="EXCLUSIVE-AREA",
        )
    return inst


def _rows_by_name(panel: DaVinciConfigPanel):
    return {
        panel.refs_table.item(r, 0).text(): r
        for r in range(panel.refs_table.rowCount())
        if panel.refs_table.item(r, 0) is not None
    }


def test_foreign_and_instance_refs_displayed_readonly_in_panel(qtbot):
    panel = DaVinciConfigPanel()
    qtbot.addWidget(panel)
    panel.show_instance(_build_instance(), _build_container_def(), None)

    rows = _rows_by_name(panel)
    assert "UnsetForeignRef" in rows
    assert "StoredInstanceRef" in rows
    assert "MultiForeignRef[0]" in rows
    assert "MultiForeignRef[1]" in rows

    # 1. Unset foreign reference: meta class in col 2, empty read-only item in col 1, no combo widget
    r_unset = rows["UnsetForeignRef"]
    assert panel.refs_table.cellWidget(r_unset, 1) is None
    unset_val = panel.refs_table.item(r_unset, 1)
    assert unset_val.text() == ""
    assert not (unset_val.flags() & Qt.ItemIsEditable)
    assert panel.refs_table.item(r_unset, 2).text() == "BSW-IMPLEMENTATION"
    assert panel.refs_table.item(r_unset, 4).text() == "◯"

    # 2. Stored instance reference: read-only stored path, globe status, context tooltip, no jump on double-click
    r_inst = rows["StoredInstanceRef"]
    assert panel.refs_table.cellWidget(r_inst, 1) is None
    inst_val = panel.refs_table.item(r_inst, 1)
    assert inst_val.text() == "/COM/COMPOSITIONTYPE/MotorCtrl"
    assert not (inst_val.flags() & Qt.ItemIsEditable)
    assert "ROOT-SW-COMPOSITION-PROTOTYPE" in inst_val.toolTip()
    assert panel.refs_table.item(r_inst, 2).text() == "SW-COMPONENT-PROTOTYPE"
    assert "ROOT-SW-COMPOSITION-PROTOTYPE" in panel.refs_table.item(r_inst, 2).toolTip()
    assert panel.refs_table.item(r_inst, 4).text() == "🌐"

    jumped = []
    panel.reference_jump_requested.connect(jumped.append)
    panel._on_ref_cell_double_clicked(r_inst, 1)
    assert jumped == []

    # 3. Multi-valued foreign references: each expanded into its own read-only row
    for idx in range(2):
        r_m = rows[f"MultiForeignRef[{idx}]"]
        assert panel.refs_table.cellWidget(r_m, 1) is None
        m_item = panel.refs_table.item(r_m, 1)
        assert m_item.text() == f"/Swc/MotorCtrl/IB/EA_{idx}"
        assert not (m_item.flags() & Qt.ItemIsEditable)
        assert panel.refs_table.item(r_m, 2).text() == "EXCLUSIVE-AREA"
        assert panel.refs_table.item(r_m, 4).text() == "🌐"
