from types import SimpleNamespace

from autosar_configurator.core.config_manager import ConfigurationManager
from autosar_configurator.core.model.definition_model import EcucModuleDef
from autosar_configurator.ui.widgets.davinci_tree_view import DaVinciTreeView


def test_tree_view_distinguishes_dual_vendor_wdg_instance_labels(qapp):
    wdg_sbc_def = EcucModuleDef(short_name="Wdg", definition_ref="/MICROSAR/Wdg_30_Sbc/Wdg")
    wdg_mcal_def = EcucModuleDef(short_name="Wdg", definition_ref="/THA6_AS440_FuSa/Wdg")
    mgr_sbc = ConfigurationManager(wdg_sbc_def)
    mgr_mcal = ConfigurationManager(wdg_mcal_def)

    project = SimpleNamespace(
        name="StartApplication",
        path=None,
        module_managers={"Wdg": mgr_sbc, "Wdg_001": mgr_mcal},
        module_entries={
            "Wdg": SimpleNamespace(definition="/MICROSAR/Wdg_30_Sbc/Wdg"),
            "Wdg_001": SimpleNamespace(definition="/THA6_AS440_FuSa/Wdg"),
        },
        ecu_resources={},
    )

    tree = DaVinciTreeView()
    tree.set_project(project)

    labels = [tree.topLevelItem(i).text(0) for i in range(tree.topLevelItemCount())]
    assert len(labels) == 2
    assert "Wdg (Wdg_30_Sbc)" in labels[0]
    assert "Wdg_001" in labels[1]
    assert "Wdg_30_Sbc" not in labels[1]

