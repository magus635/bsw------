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


def test_problems_view_fix_all_tooltip_and_preserves_resized_columns(qapp):
    view = ProblemsView()
    header = view.tree.header()
    header.resizeSection(1, 210)
    header.resizeSection(2, 330)

    auto_msg = ValidationMessage(
        severity=ValidationSeverity.WARNING,
        message="Wdg.Init missing EA",
        rule_name="RteSchmRule",
        container_path="/Rte/Wdg",
        solving_action_id="sync_missing_ea",
        solving_action_label="⚡ 同步缺失临界区",
    )
    manual_msg = ValidationMessage(
        severity=ValidationSeverity.WARNING,
        message="BSW event unmapped",
        rule_name="RteSchmRule",
        container_path="/Rte/Fee",
        solving_action_id="goto_tab",
        solving_action_label="前往 Task 调度映射",
    )
    view.set_messages([auto_msg, manual_msg])

    assert header.sectionSize(1) == 210
    assert header.sectionSize(2) == 330
    assert "⚡ 同步缺失临界区：1 项" in view.fix_all_btn.toolTip()
    assert "前往 Task 调度映射" not in view.fix_all_btn.toolTip()
    auto_btn = view.tree.itemWidget(view.tree.topLevelItem(0), 4)
    manual_btn = view.tree.itemWidget(view.tree.topLevelItem(1), 4)
    assert "将纳入全部自动修复" in auto_btn.toolTip()
    assert "需手动处理，不会自动执行" in manual_btn.toolTip()

