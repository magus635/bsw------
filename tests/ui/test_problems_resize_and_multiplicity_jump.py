from types import SimpleNamespace
from PySide6.QtWidgets import QHeaderView

from autosar_configurator.core.config_manager import ConfigurationManager
from autosar_configurator.core.model.definition_model import EcucContainerDef, EcucModuleDef
from autosar_configurator.core.validation_engine import ValidationMessage, ValidationSeverity
from autosar_configurator.ui.controllers.impact_problems_controller import ImpactProblemsController
from autosar_configurator.ui.widgets.davinci_tree_view import DaVinciTreeView
from autosar_configurator.ui.widgets.problems_view import ProblemsView


def test_problems_view_all_columns_interactive_and_resizable(qapp):
    view = ProblemsView()
    header = view.tree.header()
    assert header.stretchLastSection() is False
    for col in range(5):
        assert header.sectionResizeMode(col) == QHeaderView.Interactive
    header.resizeSection(0, 300)
    header.resizeSection(1, 200)
    assert header.sectionSize(0) == 300
    assert header.sectionSize(1) == 200


def test_select_item_by_path_selects_missing_container_def_node(qapp):
    mod_def = EcucModuleDef(short_name="CanNm")
    c_def = EcucContainerDef(short_name="CanNmGlobalConfig", lower_multiplicity=1, upper_multiplicity=1)
    mod_def.containers["CanNmGlobalConfig"] = c_def
    mgr = ConfigurationManager(mod_def)

    project = SimpleNamespace(
        name="StartApplication",
        path=None,
        module_managers={"CanNm": mgr},
        module_entries={"CanNm": SimpleNamespace(definition="/MICROSAR/CanNm")},
        ecu_resources={},
    )
    tree = DaVinciTreeView()
    tree.set_project(project)

    tree.select_item_by_path("/CanNm", def_name="CanNmGlobalConfig")
    current = tree.currentItem()
    assert current is not None
    assert "CanNmGlobalConfig" in current.text(0)


def test_multiplicity_problem_activation_jumps_to_def_node(qapp):
    calls = []
    win = SimpleNamespace(
        show_basic_editor=lambda: calls.append(("show_basic_editor",)),
        tree_view=SimpleNamespace(
            select_item_by_path=lambda path, def_name=None: calls.append(("select", path, def_name))
        ),
    )
    ctrl = ImpactProblemsController(win)
    msg = ValidationMessage(
        severity=ValidationSeverity.ERROR,
        message="Container 'CanNmGlobalConfig' requires at least 1 instance(s), but only 0 exist",
        rule_name="MultiplicityValidation",
        container_path="/CanNm",
    )
    ctrl._on_problem_activated(msg)
    assert ("show_basic_editor",) in calls
    assert ("select", "/CanNm", "CanNmGlobalConfig") in calls

