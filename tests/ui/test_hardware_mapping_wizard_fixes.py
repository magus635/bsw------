"""UI regression tests for F1, F2 parity, F6, and F3 hardware mapping wizard fixes."""
import json
from pathlib import Path

import pytest
from PySide6.QtCore import Qt
from PySide6.QtGui import QUndoStack
from PySide6.QtWidgets import QFileDialog, QWizard

from autosar_configurator.core.config_manager import ConfigurationManager
from autosar_configurator.core.hardware.chip_database import (
    ChipDatabase,
    default_chips_dir,
)
from autosar_configurator.core.hardware.ecu_resource_data import flatten_ecu_resources
from autosar_configurator.core.hardware.generic_mapper import (
    GenericResourceMapper,
    MappingAction,
    MappingActionType,
)
from autosar_configurator.core.hardware.generic_resource import (
    ChipDefinition,
    GenericResourceDef,
    convert_legacy_chip,
)
from autosar_configurator.core.hardware.mapping_rule import (
    ContainerRule,
    MappingRule,
    MappingRuleLoader,
    ParameterMapping,
    UIConfig,
    get_default_rule_loader,
)
from autosar_configurator.core.hardware.project_chip_store import ProjectChipStore
from autosar_configurator.core.model.definition_model import (
    EcucContainerDef,
    EcucModuleDef,
    EcucParameterDef,
    EcucParameterType,
)
from autosar_configurator.core.packages.library import LibraryRef, scan_library
from autosar_configurator.core.parser.ecuc_def_parser import EcucDefParser
from autosar_configurator.core.parser.xdm_expression_resolver import (
    apply_chip_expressions,
)
from autosar_configurator.core.workspace_manager import WorkspaceManager, WorkspaceProject
from autosar_configurator.ui.commands import SetParameterCommand
from autosar_configurator.ui.wizards.hardware_mapping_wizard import (
    ChipSelectionPage,
    HardwareMappingWizard,
)


def _repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def _load_tha6412_with_flat():
    chip = ChipDatabase()._load_chip_from_yaml(default_chips_dir() / "THA6412_BGA516.yaml")
    return chip, flatten_ecu_resources(chip.ecu_resources)


def _make_port_manager_with_p00(flat):
    port_xdm = _repo_root() / "test_import_project/Def/plugins/Port_THA6_AS440/config/Port.xdm"
    mdef = EcucDefParser().parse_module_def_file(port_xdm)
    apply_chip_expressions(mdef, flat)
    mgr = ConfigurationManager(mdef)
    cfg_set = mgr.create_container_instance(mdef.containers["PortConfigSet"], instance_name="PortConfigSet")
    p00_def = mdef.containers["PortConfigSet"].sub_containers["PortContainer"]
    pin_def = p00_def.sub_containers["PortPin"]
    p00 = mgr.create_container_instance(p00_def, parent=cfg_set, instance_name="PortContainer_P00")
    pin_0 = mgr.create_container_instance(pin_def, parent=p00, instance_name="PortPin_P00_0")
    mgr.set_parameter_value(pin_0, "PortPinDirection", "PORT_PIN_OUT")
    mgr.set_parameter_value(pin_0, "PortPinLevelValue", "PORT_PIN_LEVEL_HIGH")
    pin_extra = mgr.create_container_instance(pin_def, parent=p00, instance_name="PortPin_P00_CustomKeep")
    return mgr, cfg_set, p00, pin_0, pin_extra


def _prepare_wizard_pages(wizard: HardwareMappingWizard, chip, module: str):
    """Inject selected chip and module into wizard pages and initialize resource page."""
    wizard.chip_page.get_data = lambda: {"chip": chip, "chip_name": chip.name}
    wizard.module_page.get_data = lambda: {"selected_modules": [module]}
    wizard.resource_page.initializePage()


def _make_rule_loader(rule: MappingRule) -> MappingRuleLoader:
    loader = MappingRuleLoader()
    loader._register_rule(rule)
    return loader


def _make_gpt_def_and_manager():
    base = "/Vendor/Gpt"
    mdef = EcucModuleDef(short_name="Gpt", definition_ref=base, ar_path=base)
    cfg_def = EcucContainerDef(
        short_name="GptChannelConfigSet",
        definition_ref=f"{base}/GptChannelConfigSet",
        lower_multiplicity=0,
        upper_multiplicity=-1,
    )
    ch_def = EcucContainerDef(
        short_name="GptChannelConfiguration",
        definition_ref=f"{base}/GptChannelConfigSet/GptChannelConfiguration",
        lower_multiplicity=0,
        upper_multiplicity=-1,
    )
    for name, ptype in (
        ("GptChannelId", EcucParameterType.INTEGER),
        ("GptChannelMode", EcucParameterType.STRING),
        ("GptChannelTickFrequency", EcucParameterType.INTEGER),
        ("GptChannelTickValueMax", EcucParameterType.INTEGER),
        ("GptEnableWakeup", EcucParameterType.BOOLEAN),
    ):
        ch_def.add_parameter(EcucParameterDef(
            short_name=name, param_type=ptype,
            definition_ref=f"{base}/GptChannelConfigSet/GptChannelConfiguration/{name}",
        ))
    cfg_def.add_sub_container(ch_def)
    mdef.add_container(cfg_def)
    mgr = ConfigurationManager(mdef)
    cfg = mgr.create_container_instance(cfg_def, instance_name="GptChannelConfigSet")
    return mgr, cfg, ch_def


# ---------------------------------------------------------------------------
# F1 UI tests
# ---------------------------------------------------------------------------


def test_f1_port_all_deselected_produces_zero_actions_and_keeps_p00_untouched(qtbot):
    chip, flat = _load_tha6412_with_flat()
    mgr, cfg_set, p00, pin_0, _pin_extra = _make_port_manager_with_p00(flat)
    before_order = [p.short_name for p in p00.sub_containers]
    before_params = {k: v.value for k, v in pin_0.parameter_values.items()}

    stack = QUndoStack()
    wizard = HardwareMappingWizard(config_manager=mgr, undo_stack=stack)
    qtbot.addWidget(wizard)
    _prepare_wizard_pages(wizard, convert_legacy_chip(chip), "Port")

    res_list = wizard.resource_page._widgets["Port"]["resource_list"]
    for i in range(res_list.count()):
        res_list.item(i).setSelected(False)

    wizard.preview_page.initializePage()
    assert wizard.preview_page.actions == []

    wizard.accept()
    assert [c.short_name for c in cfg_set.sub_containers] == ["PortContainer_P00"]
    assert [p.short_name for p in p00.sub_containers] == before_order
    assert {k: v.value for k, v in pin_0.parameter_values.items()} == before_params
    assert stack.count() == 0


def test_f1_port_only_p02_selected_leaves_p00_untouched(qtbot):
    chip, flat = _load_tha6412_with_flat()
    mgr, cfg_set, p00, pin_0, _pin_extra = _make_port_manager_with_p00(flat)
    before_order = [p.short_name for p in p00.sub_containers]
    before_params = {k: v.value for k, v in pin_0.parameter_values.items()}

    stack = QUndoStack()
    wizard = HardwareMappingWizard(config_manager=mgr, undo_stack=stack)
    qtbot.addWidget(wizard)
    _prepare_wizard_pages(wizard, convert_legacy_chip(chip), "Port")

    res_list = wizard.resource_page._widgets["Port"]["resource_list"]
    for i in range(res_list.count()):
        item = res_list.item(i)
        item.setSelected(item.data(Qt.UserRole) == "P02")

    wizard.preview_page.initializePage()
    assert wizard.preview_page.actions
    assert all("P02" in a.container_path for a in wizard.preview_page.actions)
    assert not any("P00" in a.container_path for a in wizard.preview_page.actions)

    wizard.accept()
    assert [c.short_name for c in cfg_set.sub_containers] == ["PortContainer_P00", "PortContainer_P02"]
    assert [p.short_name for p in p00.sub_containers] == before_order
    assert {k: v.value for k, v in pin_0.parameter_values.items()} == before_params


def test_f1_option_prefixed_resource_id_deselected_in_table_and_list(qtbot):
    # 1. Table layout (Gpt)
    mgr, cfg, ch_def = _make_gpt_def_and_manager()
    existing = mgr.create_container_instance(
        ch_def, parent=cfg, instance_name="GptChannelConfiguration__option_A"
    )
    mgr.set_parameter_value(existing, "GptChannelMode", "GPT_CH_MODE_ONESHOT")

    chip = ChipDefinition(name="OptChip")
    chip.add_resource(GenericResourceDef("gpt_channel", "_option_A", "Option A", {"channel_id": 0}))

    stack = QUndoStack()
    wizard = HardwareMappingWizard(config_manager=mgr, undo_stack=stack)
    qtbot.addWidget(wizard)
    _prepare_wizard_pages(wizard, chip, "Gpt")
    wizard.resource_page._widgets["Gpt"]["resources"]["_option_A"]["enable"].setChecked(False)

    wizard.preview_page.initializePage()
    assert wizard.preview_page.actions == []
    wizard.accept()
    assert existing.parameter_values["GptChannelMode"].value == "GPT_CH_MODE_ONESHOT"
    assert stack.count() == 0

    # 2. list_with_options layout (Port) with resource ID starting with '_option_'
    port_chip = ChipDefinition(name="OptPortChip")
    port_chip.add_resource(GenericResourceDef(
        "gpio_port", "_option_A", "Port _option_A", {"port_index": 0, "pin_count": 1, "pins": [0]}
    ))
    wizard2 = HardwareMappingWizard(config_manager=None)
    qtbot.addWidget(wizard2)
    _prepare_wizard_pages(wizard2, port_chip, "Port")
    res_list = wizard2.resource_page._widgets["Port"]["resource_list"]
    for i in range(res_list.count()):
        res_list.item(i).setSelected(False)
    data = wizard2.resource_page.get_data()
    assert data["user_configs"]["Port"]["_option_A"]["enable"] is False
    wizard2.preview_page.initializePage()
    assert wizard2.preview_page.actions == []


def test_f1_normal_single_select_and_select_all(qtbot):
    chip = ChipDefinition(name="NormalGpt")
    chip.add_resource(GenericResourceDef("gpt_channel", "T0", "T0", {"channel_id": 0}))
    chip.add_resource(GenericResourceDef("gpt_channel", "T1", "T1", {"channel_id": 1}))

    # Single select
    mgr1, cfg1, _ = _make_gpt_def_and_manager()
    wiz1 = HardwareMappingWizard(config_manager=mgr1, undo_stack=QUndoStack())
    qtbot.addWidget(wiz1)
    _prepare_wizard_pages(wiz1, chip, "Gpt")
    wiz1.resource_page._widgets["Gpt"]["resources"]["T0"]["enable"].setChecked(True)
    wiz1.resource_page._widgets["Gpt"]["resources"]["T1"]["enable"].setChecked(False)
    wiz1.preview_page.initializePage()
    assert {a.container_path for a in wiz1.preview_page.actions} == {
        "GptChannelConfigSet/GptChannelConfiguration_T0"
    }
    wiz1.accept()
    assert [c.short_name for c in cfg1.sub_containers] == ["GptChannelConfiguration_T0"]

    # Select all (default)
    mgr2, cfg2, _ = _make_gpt_def_and_manager()
    wiz2 = HardwareMappingWizard(config_manager=mgr2, undo_stack=QUndoStack())
    qtbot.addWidget(wiz2)
    _prepare_wizard_pages(wiz2, chip, "Gpt")
    wiz2.preview_page.initializePage()
    assert {a.container_path for a in wiz2.preview_page.actions} == {
        "GptChannelConfigSet/GptChannelConfiguration_T0",
        "GptChannelConfigSet/GptChannelConfiguration_T1",
    }
    wiz2.accept()
    assert [c.short_name for c in cfg2.sub_containers] == [
        "GptChannelConfiguration_T0",
        "GptChannelConfiguration_T1",
    ]


# ---------------------------------------------------------------------------
# F6 UI tests: same-name chips distinguished by source
# ---------------------------------------------------------------------------


def test_f6_same_name_external_chip_does_not_overwrite_original_entry(qtbot, tmp_path, monkeypatch):
    real_chip, _ = _load_tha6412_with_flat()
    ext_yaml = tmp_path / "external_THA6412.yaml"
    ext_yaml.write_text(
        "name: THA6412_BGA516\n"
        "description: External override\n"
        "resources:\n"
        "  gpt_channel:\n"
        "    - resource_id: External\n"
        "      display_name: External\n"
        "      properties:\n"
        "        channel_id: 0\n",
        encoding="utf-8",
    )

    library = ChipDatabase()
    library.register_chip(real_chip)
    ProjectChipStore(tmp_path).save(real_chip)
    project = WorkspaceProject("p", tmp_path / "p.dpa")
    project.selected_chip = "THA6412_BGA516"
    project.chip_database = library

    mgr, cfg, _ = _make_gpt_def_and_manager()
    wizard = HardwareMappingWizard(config_manager=mgr, project_path=tmp_path, project=project, undo_stack=QUndoStack())
    qtbot.addWidget(wizard)
    # Replace chip_page database with isolated project + library copy of real THA6412
    wizard.chip_page.chip_database = library
    wizard.chip_page._populate_chips()

    orig_idx = wizard.chip_page.chip_combo.currentIndex()
    assert wizard.chip_page.selected_chip.name == "THA6412_BGA516"
    assert len(wizard.chip_page.selected_chip.get_resources("gpt_channel")) == 6

    monkeypatch.setattr(QFileDialog, "getOpenFileName", lambda *a, **k: (str(ext_yaml), ""))
    wizard.chip_page._load_chip_from_file()
    ext_idx = wizard.chip_page.chip_combo.currentIndex()
    assert ext_idx != orig_idx
    assert [r.resource_id for r in wizard.chip_page.selected_chip.get_resources("gpt_channel")] == ["External"]
    assert "gpt_channel: 1 items" in wizard.chip_page.chip_info_text.toPlainText()

    # Switch back to the original project copy entry
    wizard.chip_page.chip_combo.setCurrentIndex(orig_idx)
    basetimers = [r.resource_id for r in wizard.chip_page.selected_chip.get_resources("gpt_channel")]
    assert basetimers == [f"BASETIMER{i}" for i in range(6)]
    assert "gpt_channel: 6 items" in wizard.chip_page.chip_info_text.toPlainText()

    wizard.module_page.get_data = lambda: {"selected_modules": ["Gpt"]}
    wizard.resource_page.initializePage()
    assert set(wizard.resource_page._widgets["Gpt"]["resources"].keys()) == {
        f"BASETIMER{i}" for i in range(6)
    }
    wizard.preview_page.initializePage()
    wizard.accept()
    assert [c.short_name for c in cfg.sub_containers] == [
        f"GptChannelConfiguration_BASETIMER{i}" for i in range(6)
    ]

    # Now switch to the external loaded entry and map into a fresh manager
    mgr_ext, cfg_ext, _ = _make_gpt_def_and_manager()
    wizard.config_manager = mgr_ext
    wizard.chip_page.chip_combo.setCurrentIndex(ext_idx)
    assert [r.resource_id for r in wizard.chip_page.selected_chip.get_resources("gpt_channel")] == ["External"]
    assert "gpt_channel: 1 items" in wizard.chip_page.chip_info_text.toPlainText()
    wizard.resource_page.initializePage()
    assert list(wizard.resource_page._widgets["Gpt"]["resources"].keys()) == ["External"]
    wizard.preview_page.initializePage()
    wizard.accept()
    assert [c.short_name for c in cfg_ext.sub_containers] == ["GptChannelConfiguration_External"]


# ---------------------------------------------------------------------------
# F3 tests: undo restores unset state; partial-failure undo/redo exact
# ---------------------------------------------------------------------------


def test_f3_set_parameter_command_undo_removes_unset_optional_params_and_persists(tmp_path):
    def_xml = """<?xml version="1.0" encoding="UTF-8"?>
<AUTOSAR xmlns="http://autosar.org/schema/r4.0">
  <AR-PACKAGES><AR-PACKAGE><SHORT-NAME>Vendor</SHORT-NAME><ELEMENTS>
    <ECUC-MODULE-DEF><SHORT-NAME>OptMod</SHORT-NAME><CONTAINERS>
      <ECUC-PARAM-CONF-CONTAINER-DEF>
        <SHORT-NAME>General</SHORT-NAME>
        <LOWER-MULTIPLICITY>0</LOWER-MULTIPLICITY><UPPER-MULTIPLICITY>1</UPPER-MULTIPLICITY>
        <PARAMETERS>
          <ECUC-INTEGER-PARAM-DEF>
            <SHORT-NAME>OptNoDefault</SHORT-NAME>
            <LOWER-MULTIPLICITY>0</LOWER-MULTIPLICITY><UPPER-MULTIPLICITY>1</UPPER-MULTIPLICITY>
          </ECUC-INTEGER-PARAM-DEF>
          <ECUC-INTEGER-PARAM-DEF>
            <SHORT-NAME>OptWithDefault</SHORT-NAME>
            <LOWER-MULTIPLICITY>0</LOWER-MULTIPLICITY><UPPER-MULTIPLICITY>1</UPPER-MULTIPLICITY>
            <DEFAULT-VALUE>42</DEFAULT-VALUE>
          </ECUC-INTEGER-PARAM-DEF>
        </PARAMETERS>
      </ECUC-PARAM-CONF-CONTAINER-DEF>
    </CONTAINERS></ECUC-MODULE-DEF>
  </ELEMENTS></AR-PACKAGE></AR-PACKAGES>
</AUTOSAR>"""
    pkg = tmp_path / "lib" / "OptMod"
    (pkg / "def").mkdir(parents=True)
    (pkg / "def" / "OptMod.arxml").write_text(def_xml, encoding="utf-8")
    (pkg / "module.json").write_text(json.dumps({
        "schema": 1, "module": "OptMod", "definition": "/Vendor/OptMod",
        "files": ["def/OptMod.arxml"], "pre": [], "rec": [],
    }), encoding="utf-8")

    wm = WorkspaceManager()
    project = wm.create_project("UndoProj", tmp_path / "proj" / "UndoProj.dpa", format_version=8)
    project.selected_chip = None
    project.module_libraries.append(LibraryRef(path=(tmp_path / "lib").as_posix(), kind="package"))
    [loaded_pkg] = scan_library(project.module_libraries[0], tmp_path / "proj")
    mgr = project.add_module_from_package(loaded_pkg, 0, persist=True)

    container = mgr.create_container_instance(mgr.module_def.containers["General"])
    container.remove_parameter_value("OptWithDefault")
    assert "OptNoDefault" not in container.parameter_values
    assert "OptWithDefault" not in container.parameter_values

    stack = QUndoStack()
    stack.push(SetParameterCommand(mgr, container, "OptNoDefault", 11))
    stack.push(SetParameterCommand(mgr, container, "OptWithDefault", 99))
    assert container.parameter_values["OptNoDefault"].value == 11
    assert container.parameter_values["OptWithDefault"].value == 99

    stack.undo()
    stack.undo()
    assert "OptNoDefault" not in container.parameter_values
    assert "OptWithDefault" not in container.parameter_values
    assert stack.isClean() is True

    wm.save_project()
    reloaded, failed = WorkspaceManager().load_project(Path(project.path))
    assert failed == []
    reloaded_container = reloaded.module_managers["OptMod"].configuration.containers[0]
    assert "OptNoDefault" not in reloaded_container.parameter_values
    assert "OptWithDefault" not in reloaded_container.parameter_values

    stack.redo()
    stack.redo()
    assert container.parameter_values["OptNoDefault"].value == 11
    assert container.parameter_values["OptWithDefault"].value == 99


def test_f3_tha6412_adc_partial_failure_undo_redo_exact(qtbot):
    chip, flat = _load_tha6412_with_flat()
    adc_xdm = _repo_root() / "test_import_project/Def/plugins/Adc_THA6_AS440/config/Adc.xdm"
    adc_def = EcucDefParser().parse_module_def_file(adc_xdm)
    apply_chip_expressions(adc_def, flat)
    adc_mgr = ConfigurationManager(adc_def)
    cfg_set = adc_mgr.create_container_instance(adc_def.containers["AdcConfigSet"], instance_name="AdcConfigSet")

    stack = QUndoStack()
    wizard = HardwareMappingWizard(config_manager=adc_mgr, undo_stack=stack)
    qtbot.addWidget(wizard)
    _prepare_wizard_pages(wizard, convert_legacy_chip(chip), "Adc")

    res_widgets = wizard.resource_page._widgets["Adc"]["resources"]
    for idx, (res_id, wmap) in enumerate(res_widgets.items()):
        wmap["enable"].setChecked(idx < 3)

    wizard.preview_page.initializePage()
    wizard.accept()

    res = wizard.last_mapping_result
    assert res is not None
    assert res.applied == 6
    assert res.failed == 6
    assert len(res.errors) == 6
    assert len(cfg_set.sub_containers) == 3
    assert all(u.parameter_values["AdcPrescale"].value == 4 for u in cfg_set.sub_containers)
    assert stack.count() == 1
    assert stack.index() == 1

    stack.undo()
    assert len(cfg_set.sub_containers) == 0
    assert stack.index() == 0
    assert stack.isClean() is True

    stack.redo()
    assert len(cfg_set.sub_containers) == 3
    assert all(u.parameter_values["AdcPrescale"].value == 4 for u in cfg_set.sub_containers)
    assert stack.index() == 1


def test_f3_tha6412_mcu_partial_failure_undo_redo_exact(qtbot):
    chip, flat = _load_tha6412_with_flat()
    mcu_xdm = _repo_root() / "test_import_project/Def/plugins/Mcu_THA6_AS440/config/Mcu.xdm"
    mcu_def = EcucDefParser().parse_module_def_file(mcu_xdm)
    apply_chip_expressions(mcu_def, flat)
    mcu_mgr = ConfigurationManager(mcu_def)
    mc = mcu_mgr.create_container_instance(
        mcu_def.containers["McuModuleConfiguration"], instance_name="McuModuleConfiguration"
    )
    clk_cfg = mcu_mgr.create_container_instance(
        mcu_def.containers["McuModuleConfiguration"].sub_containers["McuClockSettingConfig"],
        parent=mc,
        instance_name="McuClockSettingConfig",
    )

    stack = QUndoStack()
    wizard = HardwareMappingWizard(config_manager=mcu_mgr, undo_stack=stack)
    qtbot.addWidget(wizard)
    _prepare_wizard_pages(wizard, convert_legacy_chip(chip), "Mcu")

    wizard.preview_page.initializePage()
    wizard.accept()

    res = wizard.last_mapping_result
    assert res is not None
    assert res.applied == 6
    assert res.failed == 3
    assert len(res.errors) == 3
    assert all("McuClockReferencePointEnabled" in e["error"] for e in res.errors)
    assert len(clk_cfg.sub_containers) == 3
    expected_freqs = {
        a.container_path.split("/")[-1]: float(a.value)
        for a in wizard.preview_page.actions
        if a.parameter_name == "McuClockReferencePointFrequency"
    }
    freqs = {c.short_name: c.parameter_values["McuClockReferencePointFrequency"].value for c in clk_cfg.sub_containers}
    assert set(freqs.keys()) == {
        "McuClockReferencePoint_PLL0",
        "McuClockReferencePoint_XTAL",
        "McuClockReferencePoint_IRC",
    }
    assert freqs == expected_freqs
    assert stack.count() == 1
    assert stack.index() == 1

    stack.undo()
    assert len(clk_cfg.sub_containers) == 0
    assert stack.index() == 0
    assert stack.isClean() is True

    stack.redo()
    assert len(clk_cfg.sub_containers) == 3
    redo_freqs = {c.short_name: c.parameter_values["McuClockReferencePointFrequency"].value for c in clk_cfg.sub_containers}
    assert redo_freqs == freqs
    assert stack.index() == 1


def test_f3_zero_effective_commands_does_not_push_empty_macro(qtbot):
    mgr, cfg, _ = _make_gpt_def_and_manager()
    stack = QUndoStack()
    wizard = HardwareMappingWizard(config_manager=mgr, undo_stack=stack)
    qtbot.addWidget(wizard)
    mapper = GenericResourceMapper(ChipDefinition(name="Empty"), get_default_rule_loader())

    actions = [
        MappingAction(MappingActionType.CREATE_CONTAINER, "OtherMod", "OtherRoot"),
        MappingAction(MappingActionType.SET_PARAMETER, "Gpt", "GptChannelConfigSet/Missing", "GptChannelId", 1),
    ]
    res = wizard._apply_actions_via_undo_stack(mapper, actions)
    assert res.applied == 0
    assert stack.count() == 0
    assert stack.isClean() is True


def test_f2_wizard_and_direct_apply_actions_parity_on_conflict_and_ambiguity(qtbot):
    def _build_env():
        base = "/Vendor/TestMod"
        mdef = EcucModuleDef(short_name="TestMod", definition_ref=base, ar_path=base)
        root_def = EcucContainerDef(short_name="Root", definition_ref=f"{base}/Root", lower_multiplicity=0, upper_multiplicity=-1)
        row_def = EcucContainerDef(short_name="Row", definition_ref=f"{base}/Root/Row", lower_multiplicity=0, upper_multiplicity=-1)
        row_def.add_parameter(EcucParameterDef(short_name="Val", param_type=EcucParameterType.STRING, definition_ref=f"{base}/Root/Row/Val"))
        other_def = EcucContainerDef(short_name="Other", definition_ref=f"{base}/Root/Other", lower_multiplicity=0, upper_multiplicity=-1)
        other_def.add_parameter(EcucParameterDef(short_name="Val", param_type=EcucParameterType.STRING, definition_ref=f"{base}/Root/Other/Val"))
        root_def.add_sub_container(row_def)
        root_def.add_sub_container(other_def)
        mdef.add_container(root_def)
        return ConfigurationManager(mdef), root_def, other_def

    chip = ChipDefinition(name="Neutral")
    chip.add_resource(GenericResourceDef("row_item", "A", "Item A", {"val": "bad"}))
    rule = MappingRule(
        module="TestMod",
        resource_type="row_item",
        containers=[ContainerRule(
            path_template="Root/Row_{resource.resource_id}",
            parameters=[ParameterMapping(name="Val", source="resource.properties.val")],
        )],
    )
    mapper = GenericResourceMapper(chip, _make_rule_loader(rule))
    actions = mapper.generate_mapping("TestMod")

    # Conflict parity
    mgr_direct, root_d, other_d = _build_env()
    rd = mgr_direct.create_container_instance(root_d, instance_name="Root")
    od = mgr_direct.create_container_instance(other_d, parent=rd, instance_name="Row_A")
    mgr_direct.set_parameter_value(od, "Val", "keep")
    res_direct = GenericResourceMapper.apply_actions(actions, mgr_direct)

    mgr_wiz, root_w, other_w = _build_env()
    rw = mgr_wiz.create_container_instance(root_w, instance_name="Root")
    ow = mgr_wiz.create_container_instance(other_w, parent=rw, instance_name="Row_A")
    mgr_wiz.set_parameter_value(ow, "Val", "keep")
    stack = QUndoStack()
    wizard = HardwareMappingWizard(config_manager=mgr_wiz, undo_stack=stack)
    qtbot.addWidget(wizard)
    res_wiz = wizard._apply_actions_via_undo_stack(mapper, actions)

    assert (res_wiz.applied, res_wiz.skipped, res_wiz.failed) == (
        res_direct.applied, res_direct.skipped, res_direct.failed
    )
    assert res_direct.failed >= 1
    assert any("conflict" in e["error"].lower() for e in res_direct.errors)
    assert any("conflict" in e["error"].lower() for e in res_wiz.errors)
    assert ow.parameter_values["Val"].value == "keep"
    assert od.parameter_values["Val"].value == "keep"
    assert stack.count() == 0

    # Ambiguity parity
    mgr_amb_d, root_ad, _ = _build_env()
    mgr_amb_d.create_container_instance(root_ad, instance_name="First")
    mgr_amb_d.create_container_instance(root_ad, instance_name="Second")
    res_amb_d = GenericResourceMapper.apply_actions(actions, mgr_amb_d)

    mgr_amb_w, root_aw, _ = _build_env()
    mgr_amb_w.create_container_instance(root_aw, instance_name="First")
    mgr_amb_w.create_container_instance(root_aw, instance_name="Second")
    stack_amb = QUndoStack()
    wizard_amb = HardwareMappingWizard(config_manager=mgr_amb_w, undo_stack=stack_amb)
    qtbot.addWidget(wizard_amb)
    res_amb_w = wizard_amb._apply_actions_via_undo_stack(mapper, actions)

    assert (res_amb_w.applied, res_amb_w.skipped, res_amb_w.failed) == (
        res_amb_d.applied, res_amb_d.skipped, res_amb_d.failed
    )
    assert res_amb_d.failed >= 1
    assert any("ambig" in e["error"].lower() for e in res_amb_d.errors)
    assert any("ambig" in e["error"].lower() for e in res_amb_w.errors)
    assert all(c.sub_containers == [] for c in mgr_amb_w.configuration.containers)
    assert stack_amb.count() == 0


# ---------------------------------------------------------------------------
# Rework Round 1 UI regression tests (CAN dangling ref, rollback, parity, P3)
# ---------------------------------------------------------------------------


def _make_overlap_env():
    import copy

    base = "/Vendor/TestMod"
    mdef = EcucModuleDef(short_name="TestMod", definition_ref=base, ar_path=base)
    root_def = EcucContainerDef(
        short_name="Root", definition_ref=f"{base}/Root", lower_multiplicity=0, upper_multiplicity=-1
    )
    row_def = EcucContainerDef(
        short_name="Row", definition_ref=f"{base}/Root/Row", lower_multiplicity=0, upper_multiplicity=-1
    )
    row_def.add_parameter(EcucParameterDef(
        short_name="Val", param_type=EcucParameterType.STRING, definition_ref=f"{base}/Root/Row/Val"
    ))
    row_def.add_parameter(EcucParameterDef(
        short_name="Num", param_type=EcucParameterType.INTEGER, definition_ref=f"{base}/Root/Row/Num"
    ))
    row_a_def = copy.deepcopy(row_def)
    row_a_def.short_name = "Row_A"
    row_a_def.definition_ref = f"{base}/Root/Row_A"
    row_a_def.parameters["Val"].definition_ref = f"{row_a_def.definition_ref}/Val"
    row_a_def.parameters["Num"].definition_ref = f"{row_a_def.definition_ref}/Num"
    other_def = EcucContainerDef(
        short_name="Other", definition_ref=f"{base}/Root/Other", lower_multiplicity=0, upper_multiplicity=-1
    )
    other_def.add_parameter(EcucParameterDef(
        short_name="Val", param_type=EcucParameterType.STRING, definition_ref=f"{base}/Root/Other/Val"
    ))
    root_def.add_sub_container(row_def)
    root_def.add_sub_container(row_a_def)
    root_def.add_sub_container(other_def)
    mdef.add_container(root_def)
    mgr = ConfigurationManager(mdef)
    root = mgr.create_container_instance(root_def, instance_name="Root")
    return mgr, root_def, row_def, row_a_def, other_def, root


@pytest.mark.parametrize("explicit_resolve", [True, False])
def test_f3_real_can_preexisting_dangling_ref_three_round_undo_redo_and_reload(
    qtbot, tmp_path, explicit_resolve
):
    from autosar_configurator.core.config_manager import ValidationError
    from autosar_configurator.ui.commands import CreateContainerCommand

    plugins = _repo_root() / "test_import_project/Def/plugins"
    lib = LibraryRef(path=str(plugins), kind="eb-plugins")
    can_pkg = next(p for p in scan_library(lib, plugins) if p.root.name.startswith("Can_"))

    wm = WorkspaceManager()
    project = wm.create_project("CanRework", tmp_path / "proj" / "CanRework.dpa", format_version=8)
    project.selected_chip = "THA6412_BGA516"
    project.module_libraries = [lib]
    mgr = project.add_module_from_package(can_pkg, 0)
    project.load_ecu_resources()
    project.apply_chip_selectors()

    can_cfg_def = mgr.module_def.containers["CanConfigSet"]
    rx_def = can_cfg_def.sub_containers["CanHardwareObject"]
    can_cfg = mgr.create_container_instance(can_cfg_def, instance_name="CanConfigSet")
    rx = mgr.create_container_instance(rx_def, parent=can_cfg, instance_name="Rx")
    ref_path = f"{can_cfg.get_path()}/CanController_CAN_CONTROLLER_00"
    rx.set_reference_value("CanControllerRef", ref_path, rx_def.references["CanControllerRef"].definition_ref)
    wm.save_project()

    # Reload from disk before running wizard
    wm, failed = WorkspaceManager().load_project(Path(project.path))
    assert failed == []
    project = wm
    wm_obj = WorkspaceManager()
    wm_obj.current_project = project
    mgr = project.module_managers["Can"]
    can_cfg = next(c for c in mgr.configuration.containers if c.short_name == "CanConfigSet")
    rx = next(c for c in can_cfg.sub_containers if c.short_name == "Rx")
    assert rx.reference_values["CanControllerRef"].is_resolved is False

    stack = QUndoStack()
    wizard = HardwareMappingWizard(config_manager=mgr, project=project, undo_stack=stack)
    qtbot.addWidget(wizard)
    chip_idx = wizard.chip_page._find_combo_index_by_chip_name("THA6412_BGA516")
    wizard.chip_page.chip_combo.setCurrentIndex(chip_idx)
    wizard.module_page.initializePage()
    mod_list = wizard.module_page.module_list
    for i in range(mod_list.count()):
        item = mod_list.item(i)
        item.setSelected(item.data(Qt.UserRole) == "Can")
    wizard.resource_page.initializePage()
    for res_id, wmap in wizard.resource_page._widgets["Can"]["resources"].items():
        wmap["enable"].setChecked(res_id == "CAN_CONTROLLER_00")
    wizard.preview_page.initializePage()
    wizard.accept()

    res = wizard.last_mapping_result
    assert res is not None
    assert (res.applied, res.skipped, res.failed) == (3, 0, 2)
    assert all("CanConfigSet/CanController_CAN_CONTROLLER_00" in e["error"] for e in res.errors)

    if explicit_resolve:
        project.resolve_all_references(force=True)
        project.build_reverse_reference_index()

    first_ctrl = next(c for c in can_cfg.sub_containers if c.short_name == "CanController_CAN_CONTROLLER_00")
    first_id = id(first_ctrl)

    for _round in range(3):
        stack.undo()
        ctrls_undo = [c for c in can_cfg.sub_containers if c.short_name == "CanController_CAN_CONTROLLER_00"]
        assert ctrls_undo == []
        assert stack.index() == 0
        assert stack.isClean() is True
        rv_undo = rx.reference_values["CanControllerRef"]
        assert rv_undo.value_ref == ref_path
        assert rv_undo.is_resolved is False
        assert project.get_instance_by_path(ref_path) is None

        wm_obj.save_project()
        disk_undo, disk_failed = WorkspaceManager().load_project(Path(project.path))
        assert disk_failed == []
        disk_cfg_u = next(c for c in disk_undo.module_managers["Can"].configuration.containers if c.short_name == "CanConfigSet")
        assert [c.short_name for c in disk_cfg_u.sub_containers if c.short_name.startswith("CanController")] == []

        stack.redo()
        ctrls_redo = [c for c in can_cfg.sub_containers if c.short_name == "CanController_CAN_CONTROLLER_00"]
        assert len(ctrls_redo) == 1
        ctrl = ctrls_redo[0]
        assert id(ctrl) == first_id
        assert ctrl.parent is can_cfg
        assert project.get_instance_by_path(ref_path) is ctrl
        assert stack.index() == 1
        if explicit_resolve:
            assert rx.reference_values["CanControllerRef"].is_resolved is True
            assert len(ctrl.referenced_by) == 1

        wm_obj.save_project()
        disk_redo, disk_failed = WorkspaceManager().load_project(Path(project.path))
        assert disk_failed == []
        disk_cfg_r = next(c for c in disk_redo.module_managers["Can"].configuration.containers if c.short_name == "CanConfigSet")
        assert [c.short_name for c in disk_cfg_r.sub_containers if c.short_name.startswith("CanController")] == [
            "CanController_CAN_CONTROLLER_00"
        ]

    # Control: normal deletion protection remains active for referenced containers
    project.resolve_all_references(force=True)
    project.build_reverse_reference_index()
    with pytest.raises(ValidationError, match="Referenced by"):
        mgr.delete_container_instance(first_ctrl, parent=can_cfg)

    # Control: calling CreateContainerCommand.redo() on an already-mounted instance never duplicates it
    dup_cmd = CreateContainerCommand(mgr, can_cfg_def.sub_containers["CanController"], can_cfg, "CanController_CAN_CONTROLLER_00")
    dup_cmd.created_instance = first_ctrl
    dup_cmd.redo()
    assert [c.short_name for c in can_cfg.sub_containers if c.short_name == "CanController_CAN_CONTROLLER_00"] == [
        "CanController_CAN_CONTROLLER_00"
    ]


def test_f3_create_observer_exception_ui_undo_redo_clean(qtbot):
    # Case 1: Single CREATE fails in post-insert observer -> clean rollback, empty stack
    mgr1, _root_d1, _row_d1, _row_a1, _other1, root1 = _make_overlap_env()

    class FailOnce:
        def __init__(self, target_name=None):
            self.fired = False
            self.target_name = target_name

        def handle_update(self, _ev, _data):
            if self.fired:
                return
            if self.target_name is None or any(c.short_name == self.target_name for c in _data.sub_containers):
                self.fired = True
                raise ValueError("post-insert observer")

    root1.attach(FailOnce())
    stack1 = QUndoStack()
    wiz1 = HardwareMappingWizard(config_manager=mgr1, undo_stack=stack1)
    qtbot.addWidget(wiz1)
    mapper = GenericResourceMapper(ChipDefinition(name="N"), get_default_rule_loader())
    res1 = wiz1._apply_actions_via_undo_stack(
        mapper,
        [
            MappingAction(MappingActionType.CREATE_CONTAINER, "TestMod", "Root/Row_Z", container_def_path="Root/Row"),
            MappingAction(MappingActionType.SET_PARAMETER, "TestMod", "Root/Row_Z", "Val", "new", container_def_path="Root/Row"),
        ],
    )
    assert (res1.applied, res1.skipped, res1.failed) == (0, 1, 1)
    assert root1.sub_containers == []
    assert stack1.count() == 0
    assert stack1.isClean() is True

    # Case 2: Item 1 succeeds, Item 2 fails on observer -> Item 1 cleanly undo/redoable
    mgr2, _root_d2, _row_d2, _row_a2, _other2, root2 = _make_overlap_env()
    root2.attach(FailOnce(target_name="Row_2"))
    stack2 = QUndoStack()
    wiz2 = HardwareMappingWizard(config_manager=mgr2, undo_stack=stack2)
    qtbot.addWidget(wiz2)
    res2 = wiz2._apply_actions_via_undo_stack(
        mapper,
        [
            MappingAction(MappingActionType.CREATE_CONTAINER, "TestMod", "Root/Row_1", container_def_path="Root/Row"),
            MappingAction(MappingActionType.SET_PARAMETER, "TestMod", "Root/Row_1", "Val", "v1", container_def_path="Root/Row"),
            MappingAction(MappingActionType.CREATE_CONTAINER, "TestMod", "Root/Row_2", container_def_path="Root/Row"),
            MappingAction(MappingActionType.SET_PARAMETER, "TestMod", "Root/Row_2", "Val", "v2", container_def_path="Root/Row"),
        ],
    )
    assert (res2.applied, res2.skipped, res2.failed) == (2, 1, 1)
    assert [c.short_name for c in root2.sub_containers] == ["Row_1"]
    assert stack2.count() == 1
    stack2.undo()
    assert root2.sub_containers == []
    assert stack2.isClean() is True
    stack2.redo()
    assert [c.short_name for c in root2.sub_containers] == ["Row_1"]
    assert root2.sub_containers[0].parameter_values["Val"].value == "v1"


def test_f3_set_parameter_command_abnormal_old_values_undo_redo():
    # 1. Out-of-range legacy enum 'OLD' not in ['new']
    mgr1, _root_d1, row_d1, _ra1, _o1, root1 = _make_overlap_env()
    c1 = mgr1.create_container_instance(row_d1, parent=root1, instance_name="Row_Z")
    v1 = row_d1.parameters["Val"]
    v1.param_type = EcucParameterType.ENUMERATION
    v1.literals = ["new"]
    c1.set_parameter_value("Val", "OLD", v1.definition_ref)
    st1 = QUndoStack()
    st1.push(SetParameterCommand(mgr1, c1, "Val", "new"))
    assert c1.parameter_values["Val"].value == "new"
    st1.undo()
    assert c1.parameter_values["Val"].value == "OLD"
    st1.redo()
    assert c1.parameter_values["Val"].value == "new"

    # 2. Pre-existing explicit None value (key must remain present with None)
    mgr2, _root_d2, row_d2, _ra2, _o2, root2 = _make_overlap_env()
    c2 = mgr2.create_container_instance(row_d2, parent=root2, instance_name="Row_Z")
    c2.set_parameter_value("Val", None, row_d2.parameters["Val"].definition_ref)
    st2 = QUndoStack()
    st2.push(SetParameterCommand(mgr2, c2, "Val", "new"))
    st2.undo()
    assert "Val" in c2.parameter_values
    assert c2.parameter_values["Val"].value is None
    st2.redo()
    assert c2.parameter_values["Val"].value == "new"

    # 3. Pre-existing int(1) on a STRING parameter preserves exact int type
    mgr3, _root_d3, row_d3, _ra3, _o3, root3 = _make_overlap_env()
    c3 = mgr3.create_container_instance(row_d3, parent=root3, instance_name="Row_Z")
    c3.set_parameter_value("Val", 1, row_d3.parameters["Val"].definition_ref)
    st3 = QUndoStack()
    st3.push(SetParameterCommand(mgr3, c3, "Val", "new"))
    st3.undo()
    restored = c3.parameter_values["Val"].value
    assert type(restored) is int and restored == 1
    st3.redo()
    assert c3.parameter_values["Val"].value == "new"


def test_f2_ui_and_api_parity_none_refs_explicit_abs_cross_module(qtbot, tmp_path):
    from autosar_configurator.core.model.definition_model import EcucReferenceDef

    def _run_pair(setup_fn, actions_fn, check_fn):
        mgr_api, ctx_api = setup_fn()
        mgr_ui, ctx_ui = setup_fn()
        acts_api = actions_fn(mgr_api, ctx_api)
        acts_ui = actions_fn(mgr_ui, ctx_ui)
        mapper = GenericResourceMapper(ChipDefinition(name="N"), get_default_rule_loader())
        stack = QUndoStack()
        wiz = HardwareMappingWizard(config_manager=mgr_ui, undo_stack=stack)
        qtbot.addWidget(wiz)
        r_api = GenericResourceMapper.apply_actions(acts_api, mgr_api)
        r_ui = wiz._apply_actions_via_undo_stack(mapper, acts_ui)
        assert (r_ui.applied, r_ui.skipped, r_ui.failed) == (r_api.applied, r_api.skipped, r_api.failed)
        assert r_ui.locked == r_api.locked
        check_fn(mgr_api, ctx_api, r_api, mgr_ui, ctx_ui, r_ui, stack)

    # 1. SET_PARAMETER(None) clears both STRING and INTEGER
    def _setup_params():
        mgr, _rd, row_d, _ra, _od, root = _make_overlap_env()
        c = mgr.create_container_instance(row_d, parent=root, instance_name="Row_B")
        mgr.set_parameter_value(c, "Val", "old")
        mgr.set_parameter_value(c, "Num", 1)
        return mgr, c

    _run_pair(
        _setup_params,
        lambda _m, _c: [
            MappingAction(MappingActionType.SET_PARAMETER, "TestMod", "Root/Row_B", "Val", None),
            MappingAction(MappingActionType.SET_PARAMETER, "TestMod", "Root/Row_B", "Num", None),
        ],
        lambda _ma, ca, ra, _mu, cu, ru, _st: (
            assert_eq((ra.applied, ra.failed), (2, 0))
            or assert_eq(ca.parameter_values, {})
            or assert_eq(cu.parameter_values, {})
        ),
    )

    # 2. SET_REFERENCE (valid + 3-round undo/redo, incompatible rejected, empty cleared, FOREIGN/INSTANCE)
    def _setup_refs():
        mgr, _rd, row_d, _ra, other_d, root = _make_overlap_env()
        row_d.add_reference(EcucReferenceDef(
            short_name="Ref", definition_ref=f"{row_d.definition_ref}/Ref", destination_ref=other_d.definition_ref
        ))
        row_d.add_reference(EcucReferenceDef(
            short_name="ForeignRef", definition_ref=f"{row_d.definition_ref}/ForeignRef", reference_kind="FOREIGN"
        ))
        row_d.add_reference(EcucReferenceDef(
            short_name="InstRef", definition_ref=f"{row_d.definition_ref}/InstRef", reference_kind="INSTANCE"
        ))
        row = mgr.create_container_instance(row_d, parent=root, instance_name="Row_Z")
        tgt = mgr.create_container_instance(other_d, parent=root, instance_name="Target")
        return mgr, (root, row, tgt)

    _run_pair(
        _setup_refs,
        lambda _m, ctx: [
            MappingAction(MappingActionType.SET_REFERENCE, "TestMod", "Root/Row_Z", "Ref", ctx[2].get_path()),
            MappingAction(MappingActionType.SET_REFERENCE, "TestMod", "Root/Row_Z", "Ref", ctx[0].get_path()),
            MappingAction(MappingActionType.SET_REFERENCE, "TestMod", "Root/Row_Z", "ForeignRef", "/Ext/F"),
            MappingAction(MappingActionType.SET_REFERENCE, "TestMod", "Root/Row_Z", "InstRef", "/Ext/I"),
        ],
        lambda _ma, ca, ra, _mu, cu, ru, st: (
            assert_eq((ra.applied, ra.failed), (3, 1)),
            assert_eq(ca[1].reference_values["Ref"].target is ca[2], True),
            assert_eq(cu[1].reference_values["Ref"].target is cu[2], True),
            assert_eq(len(ca[2].referenced_by), 1),
            assert_eq(len(cu[2].referenced_by), 1),
            assert_eq(ca[1].reference_values["ForeignRef"].dest_type, "ECUC-FOREIGN-REFERENCE-DEF"),
            assert_eq(cu[1].reference_values["InstRef"].is_instance_reference, True),
            _check_ref_three_rounds(st, cu[1], cu[2]),
        ),
    )

    # Empty string clears ref in both API and UI
    _run_pair(
        _setup_refs,
        lambda _m, ctx: [
            MappingAction(MappingActionType.SET_REFERENCE, "TestMod", "Root/Row_Z", "Ref", ctx[2].get_path()),
            MappingAction(MappingActionType.SET_REFERENCE, "TestMod", "Root/Row_Z", "Ref", ""),
        ],
        lambda _ma, ca, ra, _mu, cu, _ru, _st: (
            assert_eq((ra.applied, ra.failed), (2, 0)),
            assert_eq("Ref" not in ca[1].reference_values, True),
            assert_eq("Ref" not in cu[1].reference_values, True),
            assert_eq(ca[2].referenced_by, []),
            assert_eq(cu[2].referenced_by, []),
        ),
    )

    # 3. Explicit absolute container_def_path & cross-module Alien def
    def _setup_abs():
        mgr, _rd, _row_d, row_a_d, _od, root = _make_overlap_env()
        c = mgr.create_container_instance(row_a_d, parent=root, instance_name="Row_A_B")
        mgr.set_parameter_value(c, "Val", "keep")
        return mgr, c

    _run_pair(
        _setup_abs,
        lambda _m, _c: [
            MappingAction(MappingActionType.CREATE_CONTAINER, "TestMod", "Root/Row_A_B", container_def_path="/Vendor/TestMod/Root/Row"),
            MappingAction(MappingActionType.SET_PARAMETER, "TestMod", "Root/Row_A_B", "Val", "new", container_def_path="/Vendor/TestMod/Root/Row"),
        ],
        lambda _ma, ca, ra, _mu, cu, _ru, st: (
            assert_eq((ra.applied, ra.skipped, ra.failed), (0, 1, 1)),
            assert_eq(ca.parameter_values["Val"].value, "keep"),
            assert_eq(cu.parameter_values["Val"].value, "keep"),
            assert_eq(st.count(), 0),
        ),
    )

    def _setup_alien():
        mgr, _rd, row_d, _ra, _od, root = _make_overlap_env()
        c = mgr.create_container_instance(row_d, parent=root, instance_name="Row_Z")
        mgr.set_parameter_value(c, "Val", "keep")
        c.definition_ref = "/Vendor/Alien/Root/Row"
        return mgr, c

    _run_pair(
        _setup_alien,
        lambda _m, _c: [
            MappingAction(MappingActionType.CREATE_CONTAINER, "TestMod", "Root/Row_Z", container_def_path="Root/Row"),
            MappingAction(MappingActionType.SET_PARAMETER, "TestMod", "Root/Row_Z", "Val", "new", container_def_path="Root/Row"),
        ],
        lambda _ma, ca, ra, _mu, cu, _ru, st: (
            assert_eq((ra.applied, ra.skipped, ra.failed), (0, 1, 1)),
            assert_eq(ca.parameter_values["Val"].value, "keep"),
            assert_eq(cu.parameter_values["Val"].value, "keep"),
            assert_eq(st.count(), 0),
        ),
    )

    # 4. Special/Row_{id} and Root/Row_B{id}
    chip = ChipDefinition(name="N")
    chip.add_resource(GenericResourceDef("row", "Z", "Z", {"val": "new"}))
    for tpl, parent_name, child_name in (
        ("Special/Row_{resource.resource_id}", "Special", "Row_Z"),
        ("Root/Row_B{resource.resource_id}", "Root", "Row_BZ"),
    ):
        rule = MappingRule("TestMod", "row", containers=[ContainerRule(
            path_template=tpl,
            parameters=[ParameterMapping(name="Val", source="resource.properties.val")],
        )])
        acts = GenericResourceMapper(chip, _make_rule_loader(rule)).generate_mapping("TestMod")

        def _setup_custom(pn=parent_name):
            mgr, _rd, _row_d, _ra, _od, root = _make_overlap_env()
            root.short_name = pn
            return mgr, root

        _run_pair(
            _setup_custom,
            lambda _m, _r, a=acts: [MappingAction(**vars(x)) for x in a],
            lambda _ma, ca, ra, _mu, cu, _ru, _st, cn=child_name: (
                assert_eq((ra.applied, ra.skipped, ra.failed), (2, 0, 0)),
                assert_eq([x.short_name for x in ca.sub_containers], [cn]),
                assert_eq([x.short_name for x in cu.sub_containers], [cn]),
            ),
        )


def assert_eq(actual, expected):
    assert actual == expected
    return False


def _check_ref_three_rounds(stack, row, target):
    for _ in range(3):
        stack.undo()
        assert "Ref" not in row.reference_values
        assert target.referenced_by == []
        stack.redo()
        assert row.reference_values["Ref"].target is target
        assert len(target.referenced_by) == 1


def test_f6_multiple_external_labels_and_shared_library_not_mutated(qtbot, tmp_path, monkeypatch):
    from autosar_configurator.core.hardware.chip_database import ChipDefinition as LegacyChip

    lib = ChipDatabase()
    lib.register_chip(LegacyChip(name="SAME", description="LIB"))
    ProjectChipStore(tmp_path).save(LegacyChip(name="SAME", description="PROJ"))
    project = WorkspaceProject("p", tmp_path / "p.dpa")
    project.selected_chip = "SAME"
    project.chip_database = lib

    page = ChipSelectionPage(lib, tmp_path, project)
    qtbot.addWidget(page)
    # Shared library passed to ChipSelectionPage MUST remain unmutated
    assert lib.get_chip("SAME").description == "LIB"
    assert page.selected_chip.description == "PROJ"

    # Two external YAMLs with the same chip name display distinct filename labels and tooltips
    ext1 = tmp_path / "EXT1.yaml"
    ext2 = tmp_path / "EXT2.yaml"
    for fp, rid in ((ext1, "E1"), (ext2, "E2")):
        fp.write_text(
            "name: SAME\n"
            "resources:\n"
            "  gpt_channel:\n"
            f"    - resource_id: {rid}\n"
            f"      display_name: {rid}\n"
            "      properties:\n"
            "        channel_id: 0\n",
            encoding="utf-8",
        )
    monkeypatch.setattr(QFileDialog, "getOpenFileName", lambda *a, **k: (str(ext1), ""))
    page._load_chip_from_file()
    idx1 = page.chip_combo.currentIndex()
    monkeypatch.setattr(QFileDialog, "getOpenFileName", lambda *a, **k: (str(ext2), ""))
    page._load_chip_from_file()
    idx2 = page.chip_combo.currentIndex()

    label1 = page.chip_combo.itemText(idx1)
    label2 = page.chip_combo.itemText(idx2)
    assert label1 != label2
    assert "EXT1.yaml" in label1
    assert "EXT2.yaml" in label2
    assert page.chip_combo.itemData(idx1, Qt.ToolTipRole) == str(ext1.resolve())
    assert page.chip_combo.itemData(idx2, Qt.ToolTipRole) == str(ext2.resolve())


# ---------------------------------------------------------------------------
# Rework Round 2 TDD tests (Counterexamples 1, 2, 3, and GuardedUndoStack)
# ---------------------------------------------------------------------------


def _trigger_shortcut(widget, sequence):
    """Send a QKeySequence and clear modifiers stuck by Qt 6.9 offscreen QTest.keySequence."""
    from PySide6.QtTest import QTest

    try:
        QTest.keySequence(widget, sequence)
    finally:
        for mod_key in (Qt.Key_Control, Qt.Key_Shift, Qt.Key_Meta, Qt.Key_Alt):
            QTest.keyRelease(widget, mod_key)


def test_r2_maincan_map_clear_undo_clear_undo_map_and_three_rounds(qtbot, tmp_path):
    """Counterexample 1a: exact maincan.py lifecycle via DaVinciMainWindow-style GuardedUndoStack."""
    from PySide6.QtGui import QKeySequence
    from PySide6.QtTest import QTest
    from PySide6.QtWidgets import QMainWindow
    from autosar_configurator.ui.commands import GuardedUndoStack, SetReferenceCommand

    plugins = _repo_root() / "test_import_project/Def/plugins"
    lib = LibraryRef(path=str(plugins), kind="eb-plugins")
    can_pkg = next(p for p in scan_library(lib, plugins) if p.root.name.startswith("Can_"))

    wm = WorkspaceManager()
    project = wm.create_project("MainCanR2", tmp_path / "proj" / "MainCanR2.dpa", format_version=8)
    project.selected_chip = "THA6412_BGA516"
    project.module_libraries = [lib]
    mgr = project.add_module_from_package(can_pkg, 0)
    project.load_ecu_resources()
    project.apply_chip_selectors()

    can_cfg_def = mgr.module_def.containers["CanConfigSet"]
    rx_def = can_cfg_def.sub_containers["CanHardwareObject"]
    can_cfg = mgr.create_container_instance(can_cfg_def, instance_name="CanConfigSet")
    rx = mgr.create_container_instance(rx_def, parent=can_cfg, instance_name="Rx")
    ref_path = f"{can_cfg.get_path()}/CanController_CAN_CONTROLLER_00"
    ref_def = rx_def.references["CanControllerRef"]
    rx.set_reference_value("CanControllerRef", ref_path, ref_def.definition_ref)
    wm.save_project()

    # Reload from disk before running wizard
    project, failed = WorkspaceManager().load_project(Path(project.path))
    assert failed == []
    wm = WorkspaceManager()
    wm.current_project = project
    mgr = project.module_managers["Can"]
    can_cfg = next(c for c in mgr.configuration.containers if c.short_name == "CanConfigSet")
    rx = next(c for c in can_cfg.sub_containers if c.short_name == "Rx")
    orig_rv = rx.reference_values["CanControllerRef"]
    orig_meta = (
        orig_rv.definition_ref,
        orig_rv.value_ref,
        orig_rv.dest_type,
        orig_rv.value_ref_dest,
        tuple(orig_rv.context_element_refs),
        orig_rv.is_instance_reference,
        orig_rv.index,
        orig_rv.is_modified,
    )
    assert orig_rv.is_resolved is False

    win = QMainWindow()
    qtbot.addWidget(win)
    stack = GuardedUndoStack(win)
    undo_action = stack.createUndoAction(win, "Undo")
    undo_action.setShortcut(QKeySequence.Undo)
    redo_action = stack.createRedoAction(win, "Redo")
    redo_action.setShortcut(QKeySequence.Redo)
    win.addAction(undo_action)
    win.addAction(redo_action)
    win.show()
    win.activateWindow()
    qtbot.wait(15)

    wizard = HardwareMappingWizard(config_manager=mgr, project=project, undo_stack=stack)
    qtbot.addWidget(wizard)
    chip_idx = wizard.chip_page._find_combo_index_by_chip_name("THA6412_BGA516")
    wizard.chip_page.chip_combo.setCurrentIndex(chip_idx)
    wizard.module_page.initializePage()
    for i in range(wizard.module_page.module_list.count()):
        item = wizard.module_page.module_list.item(i)
        item.setSelected(item.data(Qt.UserRole) == "Can")
    wizard.resource_page.initializePage()
    for res_id, wmap in wizard.resource_page._widgets["Can"]["resources"].items():
        wmap["enable"].setChecked(res_id == "CAN_CONTROLLER_00")
    wizard.preview_page.initializePage()
    wizard.accept()

    assert (wizard.last_mapping_result.applied, wizard.last_mapping_result.failed) == (3, 2)
    project.resolve_all_references(force=True)
    project.build_reverse_reference_index()
    ctrl = next(c for c in can_cfg.sub_containers if c.short_name == "CanController_CAN_CONTROLLER_00")
    assert orig_rv.target is ctrl
    assert ctrl.referenced_by == [orig_rv]
    assert stack.index() == 1

    # Clear reference via SetReferenceCommand (same path as EditController.handle_parameter_change)
    stack.push(SetReferenceCommand(mgr, rx, "CanControllerRef", ""))
    assert stack.index() == 2
    assert "CanControllerRef" not in rx.reference_values
    assert ctrl.referenced_by == []

    # Undo clear -> exact original EcucReferenceValue object & metadata restored
    undo_action.trigger()
    assert stack.index() == 1
    assert rx.reference_values["CanControllerRef"] is orig_rv
    assert (
        orig_rv.definition_ref,
        orig_rv.value_ref,
        orig_rv.dest_type,
        orig_rv.value_ref_dest,
        tuple(orig_rv.context_element_refs),
        orig_rv.is_instance_reference,
        orig_rv.index,
        orig_rv.is_modified,
    ) == orig_meta
    assert orig_rv.target is ctrl
    assert ctrl.referenced_by == [orig_rv]

    # Undo map -> controller cleanly removed, stack index=0 clean=True
    undo_action.trigger()
    assert stack.index() == 0
    assert stack.isClean() is True
    assert [c.short_name for c in can_cfg.sub_containers if c.short_name.startswith("CanController")] == []
    assert orig_rv.is_resolved is False
    assert orig_rv.value_ref == ref_path

    # 3 full rounds Redo(map) -> Redo(clear) -> Undo(clear) -> Undo(map)
    for _ in range(3):
        redo_action.trigger()
        assert stack.index() == 1
        ctrls = [c for c in can_cfg.sub_containers if c.short_name == "CanController_CAN_CONTROLLER_00"]
        assert len(ctrls) == 1 and ctrls[0] is ctrl
        assert rx.reference_values["CanControllerRef"] is orig_rv
        assert orig_rv.target is ctrl and ctrl.referenced_by == [orig_rv]

        _trigger_shortcut(win, QKeySequence.Redo)
        assert stack.index() == 2
        assert "CanControllerRef" not in rx.reference_values
        assert ctrl.referenced_by == []

        _trigger_shortcut(win, QKeySequence.Undo)
        assert stack.index() == 1
        assert rx.reference_values["CanControllerRef"] is orig_rv
        assert orig_rv.target is ctrl and ctrl.referenced_by == [orig_rv]

        _trigger_shortcut(win, QKeySequence.Undo)
        assert stack.index() == 0 and stack.isClean() is True
        assert [c.short_name for c in can_cfg.sub_containers if c.short_name.startswith("CanController")] == []
        assert orig_rv.target is None and orig_rv.value_ref == ref_path

    # Save Format 8 project and verify reload matches cleanly
    wm.save_project()
    reloaded, r_failed = WorkspaceManager().load_project(Path(project.path))
    assert r_failed == []
    r_cfg = next(c for c in reloaded.module_managers["Can"].configuration.containers if c.short_name == "CanConfigSet")
    assert [c.short_name for c in r_cfg.sub_containers if c.short_name.startswith("CanController")] == []
    r_rx = next(c for c in r_cfg.sub_containers if c.short_name == "Rx")
    assert r_rx.reference_values["CanControllerRef"].value_ref == ref_path


def test_r2_protection_metadata_and_slot_identity_plus_param_metadata_delta():
    """Counterexample 1b: refs.py & protection.py strict metadata and slot checks."""
    from autosar_configurator.core.config_manager import ValidationError
    from autosar_configurator.core.model.definition_model import EcucReferenceDef
    from autosar_configurator.ui.commands import CreateContainerCommand, SetReferenceCommand

    def _setup_ref_env(multi=False):
        mgr, _rd, row_d, _ra, other_d, root = _make_overlap_env()
        rd = EcucReferenceDef(
            short_name="R",
            definition_ref=f"{row_d.definition_ref}/R",
            destination_ref=other_d.definition_ref,
            upper_multiplicity=-1 if multi else 1,
        )
        row_d.add_reference(rd)
        a = mgr.create_container_instance(row_d, parent=root, instance_name="Row_A")
        b = mgr.create_container_instance(row_d, parent=root, instance_name="Row_B")
        return mgr, root, other_d, rd, a, b

    for case in (
        "clear-undo",
        "unchanged",
        "plain-unresolved",
        "same-slot-new",
        "second-source",
        "changed-dest",
        "changed-defref",
        "multi-ok",
        "multi-extra",
        "multi-replaced",
    ):
        is_multi = case.startswith("multi-")
        mgr, root, other_d, rd, a, b = _setup_ref_env(multi=is_multi)
        path = f"{root.get_path()}/Target"
        if is_multi:
            a.add_multi_reference_value(
                "R", path, rd.definition_ref, 0,
                value_ref_dest="ECUC-CONTAINER-VALUE", dest_type="ECUC-REFERENCE-DEF",
            )
            orig = a.multi_reference_values["R"][0]
        else:
            a.set_reference_value(
                "R", path, rd.definition_ref,
                value_ref_dest="ECUC-CONTAINER-VALUE", dest_type="ECUC-REFERENCE-DEF",
            )
            orig = a.reference_values["R"]
        orig.is_modified = False

        cmd = CreateContainerCommand(mgr, other_d, root, "Target")
        cmd.redo()
        t = cmd.created_instance

        if case != "plain-unresolved":
            orig.target = t
            t.referenced_by.append(orig)

        if case == "clear-undo":
            edit = SetReferenceCommand(mgr, a, "R", "")
            edit.redo()
            edit.undo()
            assert a.reference_values["R"] is orig
            assert orig.dest_type == "ECUC-REFERENCE-DEF"
            assert orig.value_ref_dest == "ECUC-CONTAINER-VALUE"
            assert orig.is_modified is False
        elif case == "same-slot-new":
            SetReferenceCommand(mgr, a, "R", "").redo()
            a.set_reference_value(
                "R", path, rd.definition_ref,
                value_ref_dest=orig.value_ref_dest, dest_type=orig.dest_type,
            )
            new_rv = a.reference_values["R"]
            new_rv.is_modified = False
            new_rv.target = t
            t.referenced_by.append(new_rv)
        elif case == "second-source":
            b.set_reference_value(
                "R", path, rd.definition_ref,
                value_ref_dest=orig.value_ref_dest, dest_type=orig.dest_type,
            )
            new_rv = b.reference_values["R"]
            new_rv.is_modified = False
            new_rv.target = t
            t.referenced_by.append(new_rv)
        elif case == "changed-dest":
            orig.value_ref_dest = "OTHER"
        elif case == "changed-defref":
            orig.definition_ref = orig.definition_ref + "_different"
        elif case == "multi-extra":
            a.add_multi_reference_value(
                "R", path, rd.definition_ref, 1,
                value_ref_dest=orig.value_ref_dest, dest_type=orig.dest_type,
            )
            extra = a.multi_reference_values["R"][1]
            extra.target = t
            t.referenced_by.append(extra)
        elif case == "multi-replaced":
            a.multi_reference_values["R"].clear()
            a.add_multi_reference_value(
                "R", path, rd.definition_ref, 0,
                value_ref_dest=orig.value_ref_dest, dest_type=orig.dest_type,
            )
            new_rv = a.multi_reference_values["R"][0]
            new_rv.target = t
            t.referenced_by.append(new_rv)

        should_succeed = case in ("clear-undo", "unchanged", "plain-unresolved", "multi-ok")
        if should_succeed:
            cmd.undo()
            assert t not in root.sub_containers
            assert orig.target is None
            cmd.redo()
            assert t in root.sub_containers
            if case != "plain-unresolved":
                assert orig.target is t
                assert t.referenced_by == [orig]
        else:
            with pytest.raises(ValidationError):
                cmd.undo()
            assert t in root.sub_containers

    # SetParameterCommand.undo() preserves full metadata including is_modified=False
    mgr_p, _rdp, row_dp, _rap, _odp, root_p = _make_overlap_env()
    x = mgr_p.create_container_instance(row_dp, parent=root_p, instance_name="Row_Z")
    x.set_parameter_value("Val", None, f"{row_dp.definition_ref}/Val")
    pv = x.parameter_values["Val"]
    pv.is_modified = False
    pv.index = 3
    pv.dest_type = "LEGACY"
    before = dict(vars(pv))
    pcmd = SetParameterCommand(mgr_p, x, "Val", "new")
    pcmd.redo()
    pcmd.undo()
    assert dict(vars(x.parameter_values["Val"])) == before


def test_r2_guarded_undo_stack_blocks_shift_on_all_routes(qtbot):
    """Counterexample 1c: explicit QAction, QTest.keySequence, direct undo(), setIndex() all stay put."""
    from PySide6.QtGui import QKeySequence
    from PySide6.QtTest import QTest
    from PySide6.QtWidgets import QMainWindow
    from autosar_configurator.core.config_manager import ValidationError
    from autosar_configurator.core.model.definition_model import EcucReferenceDef
    from autosar_configurator.ui.commands import GuardedUndoStack

    mgr, _rd, row_d, _ra, other_d, root = _make_overlap_env()
    other_d.add_reference(EcucReferenceDef(
        short_name="Ref", definition_ref=f"{other_d.definition_ref}/Ref", destination_ref=row_d.definition_ref
    ))
    holder = mgr.create_container_instance(other_d, parent=root, instance_name="Holder")

    win = QMainWindow()
    qtbot.addWidget(win)
    stack = GuardedUndoStack(win)
    undo_action = stack.createUndoAction(win, "Undo")
    undo_action.setShortcut(QKeySequence.Undo)
    redo_action = stack.createRedoAction(win, "Redo")
    redo_action.setShortcut(QKeySequence.Redo)
    win.addAction(undo_action)
    win.addAction(redo_action)
    win.show()
    win.activateWindow()
    QTest.qWait(15)

    wizard = HardwareMappingWizard(config_manager=mgr, undo_stack=stack)
    qtbot.addWidget(wizard)
    mapper = GenericResourceMapper(ChipDefinition(name="N"), get_default_rule_loader())
    res = wizard._apply_actions_via_undo_stack(
        mapper,
        [
            MappingAction(MappingActionType.CREATE_CONTAINER, "TestMod", "Root/Row_Z", container_def_path="Root/Row"),
            MappingAction(MappingActionType.SET_PARAMETER, "TestMod", "Root/Row_Z", "Val", "mapped", container_def_path="Root/Row"),
        ],
    )
    assert (res.applied, res.failed) == (2, 0)
    z = next(c for c in root.sub_containers if c.short_name == "Row_Z")

    # Add an external blocking reference after mapping
    holder.set_reference_value("Ref", z.get_path(), f"{other_d.definition_ref}/Ref")
    holder.reference_values["Ref"].target = z
    z.referenced_by.append(holder.reference_values["Ref"])

    signals = []
    errors = []
    stack.indexChanged.connect(lambda i: signals.append(("idx", i)))
    stack.cleanChanged.connect(lambda c: signals.append(("clean", c)))
    stack.operationFailed.connect(lambda op, e: errors.append((op, type(e).__name__)))

    for route in ("direct", "action", "key", "setIndex"):
        errors.clear()
        if route == "direct":
            with pytest.raises(ValidationError):
                stack.undo()
        elif route == "action":
            undo_action.trigger()
        elif route == "key":
            _trigger_shortcut(win, QKeySequence.Undo)
        elif route == "setIndex":
            with pytest.raises(ValidationError):
                stack.setIndex(0)
        qtbot.wait(10)

        assert stack.index() == 1, route
        assert stack.isClean() is False, route
        assert undo_action.isEnabled() is True, route
        assert redo_action.isEnabled() is False, route
        assert z in root.sub_containers, route
        # Must NOT have half-undone Val before blocking on CreateContainerCommand
        assert z.parameter_values["Val"].value == "mapped", route
        assert signals == [], route
        assert errors == [("undo", "ValidationError")], route
        assert isinstance(stack.last_error, ValidationError), route

    # Remove blocker -> shortcut undo now succeeds cleanly
    del holder.reference_values["Ref"]
    z.referenced_by.clear()
    _trigger_shortcut(win, QKeySequence.Undo)
    qtbot.wait(10)
    assert stack.index() == 0
    assert stack.isClean() is True
    assert undo_action.isEnabled() is False
    assert redo_action.isEnabled() is True
    assert z not in root.sub_containers


def test_r2_ui_observer_exception_atomic_rollback_and_undo_redo_redeem(qtbot):
    """Counterexample 2: one-shot observer failure across initial write, clear, replace, undo, redo, redeem."""
    from autosar_configurator.core.model.definition_model import EcucReferenceDef
    from autosar_configurator.ui.commands import GuardedUndoStack

    class OnceObserver:
        def __init__(self):
            self.fired = False

        def handle_update(self, _ev, _data):
            if not self.fired:
                self.fired = True
                raise RuntimeError("post-write test observer")

    def _setup():
        mgr, _rd, row_d, _ra, other_d, root = _make_overlap_env()
        row_d.add_reference(EcucReferenceDef(
            short_name="R", definition_ref=f"{row_d.definition_ref}/R", destination_ref=other_d.definition_ref
        ))
        x = mgr.create_container_instance(row_d, parent=root, instance_name="Row_X")
        y = mgr.create_container_instance(row_d, parent=root, instance_name="Row_Y")
        old_t = mgr.create_container_instance(other_d, parent=root, instance_name="Before")
        new_t = mgr.create_container_instance(other_d, parent=root, instance_name="After")
        mgr.set_parameter_value(x, "Val", "old")
        mgr.set_parameter_value(y, "Val", "start")
        x.set_reference_value("R", old_t.get_path(), f"{row_d.definition_ref}/R")
        rv = x.reference_values["R"]
        rv.target = old_t
        old_t.referenced_by.append(rv)
        rv.is_modified = False
        root.is_modified = x.is_modified = y.is_modified = False
        stack = GuardedUndoStack()
        wiz = HardwareMappingWizard(config_manager=mgr, undo_stack=stack)
        qtbot.addWidget(wiz)
        mapper = GenericResourceMapper(ChipDefinition(name="N"), get_default_rule_loader())
        return mgr, root, x, y, old_t, new_t, rv, stack, wiz, mapper

    # 1. Mixed: Y succeeds, X fails -> X untouched, only Y in macro; Undo/Redo exact
    _m, _rt, x, y, _old, _new, _rv, st, wiz, mapper = _setup()
    x.attach(OnceObserver())
    r = wiz._apply_actions_via_undo_stack(
        mapper,
        [
            MappingAction(MappingActionType.SET_PARAMETER, "TestMod", "Root/Row_Y", "Val", "end"),
            MappingAction(MappingActionType.SET_PARAMETER, "TestMod", "Root/Row_X", "Val", "new"),
        ],
    )
    assert (r.applied, r.failed) == (1, 1)
    assert y.parameter_values["Val"].value == "end"
    assert x.parameter_values["Val"].value == "old"
    assert x.is_modified is False
    st.undo()
    assert y.parameter_values["Val"].value == "start"
    assert x.parameter_values["Val"].value == "old"
    assert (st.index(), st.isClean()) == (0, True)
    st.redo()
    assert y.parameter_values["Val"].value == "end"
    assert x.parameter_values["Val"].value == "old"

    # 2. Clear parameter / replace reference / clear reference failures leave zero partial mutation
    _m, _rt, x, _y, old_t, new_t, orig_rv, st, wiz, mapper = _setup()
    x.attach(OnceObserver())
    r_clr_p = wiz._apply_actions_via_undo_stack(
        mapper, [MappingAction(MappingActionType.SET_PARAMETER, "TestMod", "Root/Row_X", "Val", None)]
    )
    assert (r_clr_p.applied, r_clr_p.failed, st.count()) == (0, 1, 0)
    assert x.parameter_values["Val"].value == "old"

    x.attach(OnceObserver())
    r_rep_r = wiz._apply_actions_via_undo_stack(
        mapper, [MappingAction(MappingActionType.SET_REFERENCE, "TestMod", "Root/Row_X", "R", new_t.get_path())]
    )
    assert (r_rep_r.applied, r_rep_r.failed, st.count()) == (0, 1, 0)
    assert x.reference_values["R"] is orig_rv and orig_rv.target is old_t
    assert old_t.referenced_by == [orig_rv] and new_t.referenced_by == []

    x.attach(OnceObserver())
    r_clr_r = wiz._apply_actions_via_undo_stack(
        mapper, [MappingAction(MappingActionType.SET_REFERENCE, "TestMod", "Root/Row_X", "R", "")]
    )
    assert (r_clr_r.applied, r_clr_r.failed, st.count()) == (0, 1, 0)
    assert x.reference_values["R"] is orig_rv and orig_rv.target is old_t
    assert old_t.referenced_by == [orig_rv]

    # 3. Post-apply Undo observer failure: stays at index=1, clean=False, both Y=end & X=new
    _m, _rt, x, y, _old, _new, _rv, st, wiz, mapper = _setup()
    r_ok = wiz._apply_actions_via_undo_stack(
        mapper,
        [
            MappingAction(MappingActionType.SET_PARAMETER, "TestMod", "Root/Row_Y", "Val", "end"),
            MappingAction(MappingActionType.SET_PARAMETER, "TestMod", "Root/Row_X", "Val", "new"),
        ],
    )
    assert (r_ok.applied, r_ok.failed) == (2, 0)
    y.attach(OnceObserver())
    with pytest.raises(RuntimeError, match="post-write test observer"):
        st.undo()
    assert (st.index(), st.isClean()) == (1, False)
    assert (y.parameter_values["Val"].value, x.parameter_values["Val"].value) == ("end", "new")
    # Retry undo succeeds cleanly
    st.undo()
    assert (st.index(), st.isClean()) == (0, True)
    assert (y.parameter_values["Val"].value, x.parameter_values["Val"].value) == ("start", "old")

    # 4. Post-apply Redo observer failure: stays at index=0, clean=True, both Y=start & X=old
    x.attach(OnceObserver())
    with pytest.raises(RuntimeError, match="post-write test observer"):
        st.redo()
    assert (st.index(), st.isClean()) == (0, True)
    assert (y.parameter_values["Val"].value, x.parameter_values["Val"].value) == ("start", "old")
    st.redo()
    assert (st.index(), st.isClean()) == (1, False)
    assert (y.parameter_values["Val"].value, x.parameter_values["Val"].value) == ("end", "new")

    # 5. CreateContainerCommand.redo() re-mount observer failure ('redeem') leaves no ghost Row_Z
    m5, rt5, _x5, _y5, _o5, _n5, _rv5, st5, wiz5, mapper5 = _setup()
    r5 = wiz5._apply_actions_via_undo_stack(
        mapper5,
        [
            MappingAction(MappingActionType.CREATE_CONTAINER, "TestMod", "Root/Row_Z", container_def_path="Root/Row"),
            MappingAction(MappingActionType.SET_PARAMETER, "TestMod", "Root/Row_Z", "Val", "z", container_def_path="Root/Row"),
        ],
    )
    assert (r5.applied, r5.failed) == (2, 0)
    st5.undo()
    assert all(c.short_name != "Row_Z" for c in rt5.sub_containers)
    rt5.attach(OnceObserver())
    with pytest.raises(RuntimeError, match="post-write test observer"):
        st5.redo()
    assert (st5.index(), st5.isClean()) == (0, True)
    assert all(c.short_name != "Row_Z" for c in rt5.sub_containers)
    assert m5.configuration.get_instance_by_path(f"{rt5.get_path()}/Row_Z") is None
    # Retry redo succeeds cleanly
    st5.redo()
    assert (st5.index(), st5.isClean()) == (1, False)
    z5 = next(c for c in rt5.sub_containers if c.short_name == "Row_Z")
    assert z5.parameter_values["Val"].value == "z"


def test_r2_ui_dual_source_same_value_and_three_round_undo_redo(qtbot):
    """Counterexample 3: UI dual-source same-value + repeat write + 3-round Undo/Redo."""
    from collections import Counter
    from autosar_configurator.core.model.definition_model import EcucReferenceDef
    from autosar_configurator.ui.commands import GuardedUndoStack, SetReferenceCommand

    mgr, _rd, row_d, _ra, other_d, root = _make_overlap_env()
    row_d.add_reference(EcucReferenceDef(
        short_name="R", definition_ref=f"{row_d.definition_ref}/R", destination_ref=other_d.definition_ref
    ))
    a = mgr.create_container_instance(row_d, parent=root, instance_name="Row_A")
    b = mgr.create_container_instance(row_d, parent=root, instance_name="Row_B")
    target = mgr.create_container_instance(other_d, parent=root, instance_name="Target")
    path = target.get_path()

    stack = GuardedUndoStack()
    wiz = HardwareMappingWizard(config_manager=mgr, undo_stack=stack)
    qtbot.addWidget(wiz)
    mapper = GenericResourceMapper(ChipDefinition(name="N"), get_default_rule_loader())

    res = wiz._apply_actions_via_undo_stack(
        mapper,
        [
            MappingAction(MappingActionType.SET_REFERENCE, "TestMod", "Root/Row_A", "R", path),
            MappingAction(MappingActionType.SET_REFERENCE, "TestMod", "Root/Row_B", "R", path),
        ],
    )
    assert (res.applied, res.failed) == (2, 0)
    ra = a.reference_values["R"]
    rb = b.reference_values["R"]
    assert ra == rb and ra is not rb
    assert Counter(map(id, target.referenced_by)) == Counter([id(ra), id(rb)])

    # Clear B and undo clear -> exact [1, 0] -> [1, 1] with original object identity
    stack.push(SetReferenceCommand(mgr, b, "R", ""))
    assert Counter(map(id, target.referenced_by)) == Counter([id(ra)])
    stack.undo()
    assert b.reference_values["R"] is rb
    assert Counter(map(id, target.referenced_by)) == Counter([id(ra), id(rb)])

    # Repeat write on A preserves object identity and [1, 1]
    stack.push(SetReferenceCommand(mgr, a, "R", path))
    assert a.reference_values["R"] is ra
    assert Counter(map(id, target.referenced_by)) == Counter([id(ra), id(rb)])

    for _ in range(3):
        stack.undo()  # undo repeat A
        assert a.reference_values["R"] is ra
        assert Counter(map(id, target.referenced_by)) == Counter([id(ra), id(rb)])
        stack.undo()  # undo initial map A,B
        assert "R" not in a.reference_values and "R" not in b.reference_values
        assert target.referenced_by == []
        stack.redo()  # redo initial map A,B
        assert Counter(map(id, target.referenced_by)) == Counter([id(a.reference_values["R"]), id(b.reference_values["R"])])
        stack.redo()  # redo repeat A
        assert Counter(map(id, target.referenced_by)) == Counter([id(a.reference_values["R"]), id(b.reference_values["R"])])


def test_r2_mainwindow_post_shift_ui_refresh_failure_preserves_history(qtbot, monkeypatch):
    """Joint design alignment: pure UI refresh failure after shift reports error without corrupting committed model/stack."""
    from autosar_configurator.ui.commands import GuardedUndoStack, SetParameterCommand
    from autosar_configurator.ui.davinci_main_window import DaVinciMainWindow

    win = DaVinciMainWindow()
    qtbot.addWidget(win)
    assert isinstance(win.undo_stack, GuardedUndoStack)

    mgr, _rd, row_d, _ra, _od, root = _make_overlap_env()
    c = mgr.create_container_instance(row_d, parent=root, instance_name="Row_Z")
    mgr.set_parameter_value(c, "Val", "old")
    win.undo_stack.push(SetParameterCommand(mgr, c, "Val", "new"))
    assert win.undo_stack.index() == 1

    def _boom():
        raise RuntimeError("refresh exploded")

    monkeypatch.setattr(win, "_sync_embedded_workbenches_after_undo", _boom)
    win.undo_action.trigger()
    qtbot.wait(10)

    # Undo already committed and shifted cleanly; refresh failure is explicitly surfaced
    assert c.parameter_values["Val"].value == "old"
    assert win.undo_stack.index() == 0
    assert win.undo_stack.isClean() is True
    assert isinstance(getattr(win, "_last_ui_refresh_error", None), RuntimeError)
    assert "刷新失败" in win.statusbar.currentMessage()
    win.close()


def test_review_delete_command_failure_rolls_back_overrides_and_backlinks():
    """Failed DeleteContainerCommand.redo() under GuardedUndoStack must leave overrides & backlinks intact."""
    from autosar_configurator.core.config_manager import ValidationError
    from autosar_configurator.core.model.definition_model import EcucReferenceDef
    from autosar_configurator.core.workspace_manager import WorkspaceProject
    from autosar_configurator.ui.commands import DeleteContainerCommand, GuardedUndoStack

    mod = EcucModuleDef("Can", definition_ref="/AUTOSAR/EcucDefs/Can")
    c_target = EcucContainerDef("Target", definition_ref="/AUTOSAR/EcucDefs/Can/Target")
    c_other = EcucContainerDef("Other", definition_ref="/AUTOSAR/EcucDefs/Can/Other")
    r_out = EcucReferenceDef(
        "OutRef", definition_ref="/AUTOSAR/EcucDefs/Can/Target/OutRef",
        destination_ref="/AUTOSAR/EcucDefs/Can/Other",
    )
    r_in = EcucReferenceDef(
        "InRef", definition_ref="/AUTOSAR/EcucDefs/Can/Other/InRef",
        destination_ref="/AUTOSAR/EcucDefs/Can/Target",
    )
    c_target.add_reference(r_out)
    c_other.add_reference(r_in)
    mod.add_container(c_target)
    mod.add_container(c_other)

    proj = WorkspaceProject("DelTest", Path("/tmp/deltest.dpa"))
    cm = ConfigurationManager(mod, project_context=proj)
    proj.module_managers["Can"] = cm

    t = cm.create_container_instance(c_target, instance_name="Target_0")
    o = cm.create_container_instance(c_other, instance_name="Other_0")
    t.set_reference_value("OutRef", o.get_path(), r_out.definition_ref)
    t.reference_values["OutRef"].target = o
    o.referenced_by.append(t.reference_values["OutRef"])
    o.set_reference_value("InRef", t.get_path(), r_in.definition_ref)
    o.reference_values["InRef"].target = t
    t.referenced_by.append(o.reference_values["InRef"])
    cm.configuration.set_value_for_variant(f"{t.get_path()}.P", 42, "V1")

    stack = GuardedUndoStack()
    with pytest.raises(ValidationError):
        stack.push(DeleteContainerCommand(cm, t, None))

    assert stack.count() == 0
    assert t in cm.configuration.containers
    assert cm.configuration.variant_overrides == {"V1": {f"{t.get_path()}.P": 42}}
    assert any(r is t.reference_values["OutRef"] for r in o.referenced_by)


def test_review_guarded_undo_stack_deleted_action_safe(qtbot):
    """Destroying a QAction's parent widget must not cause RuntimeError on subsequent stack edits."""
    from PySide6.QtGui import QUndoCommand
    from PySide6.QtWidgets import QWidget
    from shiboken6 import delete

    from autosar_configurator.ui.commands import GuardedUndoStack

    stack = GuardedUndoStack()
    host = QWidget()
    undo_act = stack.createUndoAction(host, "Undo")
    redo_act = stack.createRedoAction(host, "Redo")
    assert undo_act is not None and redo_act is not None

    delete(host)
    # Keep Python references alive (undo_act, redo_act) while C++ objects are gone;
    # pushing/undoing must not crash or emit tracebacks.
    stack.push(QUndoCommand("cmd1"))
    stack.undo()
    stack.redo()
    assert stack.index() == 1


def test_review_detect_chip_does_not_mutate_shared_db_and_dedupes(qtbot, tmp_path):
    """ChipSelectionPage._detect_chip() must not mutate a shared ChipDatabase or add duplicate entries."""
    from autosar_configurator.core.hardware.chip_database import ChipDatabase, ChipDefinition as LegacyChipDef
    from autosar_configurator.ui.wizards.hardware_mapping_wizard import ChipSelectionPage

    proj_dir = tmp_path / "proj"
    res_dir = proj_dir / "Def" / "plugins" / "Resource_THA6206" / "resource"
    res_dir.mkdir(parents=True)
    (res_dir / "CortexR52_THA6206_LFBGA292.properties").write_text(
        "Can.MaxHwUnit: 2\n", encoding="utf-8"
    )

    shared_db = ChipDatabase()
    orig_chip = LegacyChipDef(
        name="THA6206_LFBGA292", family="THA6", package="LFBGA292",
        description="Original library chip",
    )
    shared_db.register_chip(orig_chip)

    page = ChipSelectionPage(shared_db, proj_dir, project=None)
    qtbot.addWidget(page)
    count_before = page.chip_combo.count()

    page._detect_chip()
    assert shared_db.get_chip("THA6206_LFBGA292") is orig_chip
    assert page.chip_combo.count() == count_before + 1
    assert str(page.chip_combo.currentData()).startswith("detected:")
    assert page.repair_btn.isEnabled() is False

    # Clicking detect a second time reuses the existing detected entry without duplicating
    page._detect_chip()
    assert page.chip_combo.count() == count_before + 1
    assert shared_db.get_chip("THA6206_LFBGA292") is orig_chip


def test_review_macro_precheck_undo_catches_locked_container_before_mutation():
    """_HardwareMappingMacroCommand.undo() must reject a newly locked container before mutating later cmds."""
    from autosar_configurator.core.config_manager import PreLockedError
    from autosar_configurator.ui.commands import (
        CreateContainerCommand,
        GuardedUndoStack,
        SetParameterCommand,
    )
    from autosar_configurator.ui.wizards.hardware_mapping_wizard import _HardwareMappingMacroCommand

    mgr, _rd, row_d, _ra, _od, root = _make_overlap_env()
    c_create = CreateContainerCommand(mgr, row_d, root, "Row_Locked")
    c_create.redo()
    c_set = SetParameterCommand(mgr, c_create.created_instance, "Val", "v1")
    c_set.redo()

    stack = GuardedUndoStack()
    macro = _HardwareMappingMacroCommand([c_create, c_set], "Hardware Mapping", undo_stack=stack)
    stack.push(macro)

    # Lock the created container after macro execution
    orig_check = mgr.check_editable

    def _locked(inst, name=None):
        if inst is c_create.created_instance and name is None:
            raise PreLockedError(inst.get_path())
        return orig_check(inst, name)

    mgr.check_editable = _locked
    with pytest.raises(PreLockedError):
        stack.undo()

    # Index did not move AND later SetParameterCommand was not undone before rejection
    assert stack.index() == 1
    assert c_create.created_instance in root.sub_containers
    assert c_create.created_instance.parameter_values["Val"].value == "v1"


def test_review_wizard_controller_reports_actual_skip_and_error_reasons():
    """WizardController._on_hardware_wizard_completed must surface skip/error reasons without bogus text."""
    from types import SimpleNamespace
    from autosar_configurator.ui.controllers.wizard_controller import WizardController

    shown = []
    refreshed = []
    fake_win = SimpleNamespace(
        tree_view=SimpleNamespace(refresh=lambda: refreshed.append(True)),
        statusbar=SimpleNamespace(showMessage=lambda msg, timeout=0: shown.append((msg, timeout))),
    )
    ctrl = WizardController(fake_win)
    ctrl._on_hardware_wizard_completed({
        "chip": "THA6206_LFBGA292",
        "actions_count": 3,
        "applied_count": 1,
        "skipped_count": 1,
        "failed_count": 1,
        "skip_reasons": [{"action": "a", "container_path": "P", "reason": "Pre-configured value is locked: K"}],
        "errors": [{"action": "b", "container_path": "Q", "error": "ValueError [Q]: Identity conflict"}],
    })
    assert refreshed == [True]
    assert len(shown) == 1
    msg, timeout = shown[0]
    assert "not yet implemented" not in msg
    assert "Pre-configured value is locked: K" in msg
    assert "Identity conflict" in msg
    assert timeout == 8000


def test_review_hardware_wizard_accept_emits_wizard_completed_once(qtbot):
    """HardwareMappingWizard.accept() must emit wizard_completed exactly once (no 0/0 overwrite)."""
    from autosar_configurator.ui.commands import GuardedUndoStack

    mgr, _rd, row_d, _ra, _od, root = _make_overlap_env()
    stack = GuardedUndoStack()
    wizard = HardwareMappingWizard(config_manager=mgr, undo_stack=stack)
    qtbot.addWidget(wizard)

    chip = ChipDefinition(name="SingleEmitChip")
    wizard.chip_page.selected_chip = chip
    wizard.preview_page.actions = [
        MappingAction(MappingActionType.CREATE_CONTAINER, "TestMod", "Root/Row_1", container_def_path="Root/Row"),
        MappingAction(MappingActionType.SET_PARAMETER, "TestMod", "Root/Row_1", "Val", "ok", container_def_path="Root/Row"),
    ]

    emitted = []
    wizard.wizard_completed.connect(emitted.append)
    wizard.accept()

    assert len(emitted) == 1
    assert emitted[0]["chip"] == "SingleEmitChip"
    assert emitted[0]["actions_count"] == 2
    assert emitted[0]["applied_count"] == 2
    assert emitted[0]["failed_count"] == 0
    assert wizard.collected_data == emitted[0]


def test_review_macro_double_exception_compensation_failure_invalidates_clean():
    """Double-fault during macro undo/redo compensation must resetClean() even on GuardedUndoStack."""
    from autosar_configurator.ui.commands import GuardedUndoStack, SetParameterCommand
    from autosar_configurator.ui.wizards.hardware_mapping_wizard import (
        UndoCompensationError,
        _HardwareMappingMacroCommand,
    )

    mgr, _rd, row_d, _ra, _od, root = _make_overlap_env()
    c_a = mgr.create_container_instance(row_d, parent=root, instance_name="Row_A")
    c_b = mgr.create_container_instance(row_d, parent=root, instance_name="Row_B")
    mgr.set_parameter_value(c_a, "Val", "initial")
    mgr.set_parameter_value(c_b, "Val", "initial")

    cmd_a = SetParameterCommand(mgr, c_a, "Val", "mapped")
    cmd_b = SetParameterCommand(mgr, c_b, "Val", "mapped")
    cmd_a.redo()
    cmd_b.redo()

    stack = GuardedUndoStack()
    macro = _HardwareMappingMacroCommand([cmd_a, cmd_b], "Hardware Mapping", undo_stack=stack)
    stack.push(macro)
    stack.setClean()
    assert stack.index() == 1
    assert stack.isClean() is True

    # Fault 1: undo(A) fails after undo(B) already succeeded
    orig_undo_a = cmd_a.undo
    def _fail_undo_a():
        raise RuntimeError("undo A boom")
    cmd_a.undo = _fail_undo_a

    # Fault 2: compensating redo(B) ALSO fails
    orig_redo_b = cmd_b.redo
    def _fail_redo_b():
        raise RuntimeError("compensate redo B boom")
    cmd_b.redo = _fail_redo_b

    clean_events = []
    failed_events = []
    stack.cleanChanged.connect(clean_events.append)
    stack.operationFailed.connect(lambda op, exc: failed_events.append((op, exc)))

    with pytest.raises(UndoCompensationError) as exc_info:
        stack.undo()

    err = exc_info.value
    assert err.operation == "undo"
    assert "undo A boom" in str(err.original_error)
    assert len(err.compensation_errors) == 1
    assert "compensate redo B boom" in str(err.compensation_errors[0][1])

    # Partial state occurred, so stack MUST NOT falsely report clean
    assert c_a.parameter_values["Val"].value == "mapped"
    assert c_b.parameter_values["Val"].value == "initial"
    assert stack.index() == 1
    assert stack.isClean() is False
    assert stack.cleanIndex() == -1
    assert clean_events == [False]
    assert len(failed_events) == 1
    assert failed_events[0][0] == "undo"
    assert isinstance(failed_events[0][1], UndoCompensationError)

    # Restore and test symmetric double-fault on redo()
    cmd_a.undo = orig_undo_a
    cmd_b.redo = orig_redo_b
    mgr.set_parameter_value(c_b, "Val", "mapped")
    stack.undo()
    assert stack.index() == 0
    stack.setClean()
    assert stack.isClean() is True

    def _fail_redo_b_again():
        raise RuntimeError("redo B boom")
    def _fail_undo_a_comp():
        raise RuntimeError("compensate undo A boom")
    cmd_b.redo = _fail_redo_b_again
    cmd_a.undo = _fail_undo_a_comp

    with pytest.raises(UndoCompensationError) as redo_exc:
        stack.redo()
    assert redo_exc.value.operation == "redo"
    assert stack.index() == 0
    assert stack.isClean() is False
    assert stack.cleanIndex() == -1


def test_review_mainwindow_dirty_state_on_compensation_failure_and_wizard_complete(qtbot):
    """DaVinciMainWindow dirty flags and config_panel stay consistent on wizard apply & compensation failure."""
    from autosar_configurator.ui.commands import CreateContainerCommand, SetParameterCommand
    from autosar_configurator.ui.davinci_main_window import DaVinciMainWindow
    from autosar_configurator.ui.wizards.hardware_mapping_wizard import (
        UndoCompensationError,
        _HardwareMappingMacroCommand,
    )

    win = DaVinciMainWindow()
    qtbot.addWidget(win)
    mgr, _rd, row_d, _ra, _od, root = _make_overlap_env()
    win.config_manager = mgr
    try:
        mgr.configuration.is_modified = False
        win._has_unsaved_changes = False

        # 1. Wizard completion with applied > 0 marks window & single-module config dirty; applied == 0 does not
        win.wizard_controller._on_hardware_wizard_completed({
            "chip": "C", "actions_count": 1, "applied_count": 0, "skipped_count": 1, "failed_count": 0,
        })
        assert win._has_unsaved_changes is False
        assert mgr.configuration.is_modified is False

        win.wizard_controller._on_hardware_wizard_completed({
            "chip": "C", "actions_count": 1, "applied_count": 1, "skipped_count": 0, "failed_count": 0,
        })
        assert win._has_unsaved_changes is True
        assert mgr.configuration.is_modified is True

        # 2. Simulate save, then double-fault compensation failure on undo -> must mark both dirty
        #    and clear config_panel if its displayed container was removed during partial undo.
        c_a = mgr.create_container_instance(row_d, parent=root, instance_name="Row_A")
        mgr.set_parameter_value(c_a, "Val", "initial")

        cmd_a = SetParameterCommand(mgr, c_a, "Val", "mapped")
        cmd_b = CreateContainerCommand(mgr, row_d, root, "Row_B")
        cmd_a.redo()
        cmd_b.redo()
        c_b = cmd_b.created_instance
        win.config_panel.show_instance(c_b, row_d, mgr, None)
        assert win.config_panel.current_instance is c_b

        macro = _HardwareMappingMacroCommand([cmd_a, cmd_b], "Hardware Mapping", undo_stack=win.undo_stack)
        win.undo_stack.push(macro)
        qtbot.wait(10)
        win.undo_stack.setClean()
        win._has_unsaved_changes = False
        mgr.configuration.is_modified = False

        cmd_a.undo = lambda: (_ for _ in ()).throw(RuntimeError("undo A boom"))
        cmd_b.redo = lambda: (_ for _ in ()).throw(RuntimeError("comp B boom"))

        win.undo_action.trigger()
        qtbot.wait(10)

        assert win.undo_stack.isClean() is False
        assert win._has_unsaved_changes is True
        assert mgr.configuration.is_modified is True
        assert win.config_panel.current_instance is None
        assert isinstance(win.undo_stack.last_error, UndoCompensationError)
        assert "compensation also failed" in win.statusbar.currentMessage()
    finally:
        # Reset modified flags before closing so closeEvent does not prompt in test teardown
        win._has_unsaved_changes = False
        mgr.configuration.is_modified = False
        win.close()


def test_review_try_extract_chip_does_not_overwrite_library_yaml(qtbot, tmp_path):
    """HardwareMappingWizard._try_extract_chip_from_project must not clobber existing data/chips YAML."""
    proj_dir = tmp_path / "proj"
    res_dir = proj_dir / "Def" / "plugins" / "Resource_THA6206" / "resource"
    res_dir.mkdir(parents=True)
    (res_dir / "CortexR52_THA6206_LFBGA292.properties").write_text(
        "Can.MaxHwUnit: 1\n", encoding="utf-8"
    )

    from autosar_configurator.core.hardware.chip_database import ChipDatabase, default_chips_dir
    yaml_chip = ChipDatabase(default_chips_dir()).get_chip("THA6206_LFBGA292")
    assert yaml_chip is not None

    wizard = HardwareMappingWizard(project_path=proj_dir, project=None)
    qtbot.addWidget(wizard)

    loaded = wizard.chip_database.get_chip("THA6206_LFBGA292")
    assert loaded is not None
    # Must retain the rich YAML definition (e.g. description & ports), not the bare properties stub
    assert loaded.description == yaml_chip.description
    assert len(loaded.ports) == len(yaml_chip.ports)
