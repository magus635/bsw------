"""Regression tests for F1 (unselected resources excluded) and F2 (instance/def identity).

Covers:
- F1: backward compatibility when user_config is omitted, explicit enable=False,
  explicit allow-list enable=True, and legitimate '_option_' resource IDs.
- F2: same-name different-definition conflicts, multi-underscore instance names
  (neutral, real THA6412 PortPin_P10_13, DioChannel_P00_0,
  CanController_CAN_CONTROLLER_00, GptChannelConfiguration__option_A),
  top-level suffixed containers (Root_A), order-independent top-level matching,
  and ambiguity rejection when multiple same-def top-level roots exist.
"""
from pathlib import Path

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
    get_default_rule_loader,
)
from autosar_configurator.core.model.definition_model import (
    EcucContainerDef,
    EcucModuleDef,
    EcucParameterDef,
    EcucParameterType,
    EcucReferenceDef,
)
from autosar_configurator.core.parser.ecuc_def_parser import EcucDefParser
from autosar_configurator.core.parser.xdm_expression_resolver import (
    apply_chip_expressions,
)


def _repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def _make_neutral_manager():
    """Module TestMod with Root(0..*) containing Row(0..*, Val) and Other(0..*, Val)."""
    base = "/Vendor/TestMod"
    mdef = EcucModuleDef(short_name="TestMod", definition_ref=base, ar_path=base)

    root_def = EcucContainerDef(
        short_name="Root",
        definition_ref=f"{base}/Root",
        lower_multiplicity=0,
        upper_multiplicity=-1,
    )
    root_def.add_parameter(EcucParameterDef(
        short_name="RootVal",
        param_type=EcucParameterType.STRING,
        definition_ref=f"{base}/Root/RootVal",
    ))

    row_def = EcucContainerDef(
        short_name="Row",
        definition_ref=f"{base}/Root/Row",
        lower_multiplicity=0,
        upper_multiplicity=-1,
    )
    row_def.add_parameter(EcucParameterDef(
        short_name="Val",
        param_type=EcucParameterType.STRING,
        definition_ref=f"{base}/Root/Row/Val",
    ))

    other_def = EcucContainerDef(
        short_name="Other",
        definition_ref=f"{base}/Root/Other",
        lower_multiplicity=0,
        upper_multiplicity=-1,
    )
    other_def.add_parameter(EcucParameterDef(
        short_name="Val",
        param_type=EcucParameterType.STRING,
        definition_ref=f"{base}/Root/Other/Val",
    ))

    root_def.add_sub_container(row_def)
    root_def.add_sub_container(other_def)
    mdef.add_container(root_def)
    return ConfigurationManager(mdef), root_def, row_def, other_def


def _make_rule_loader(rule: MappingRule) -> MappingRuleLoader:
    loader = MappingRuleLoader()
    loader._register_rule(rule)
    return loader


def _make_simple_def(module_name: str, top_name: str, sub_name: str, params=()):
    base = f"/Vendor/{module_name}"
    mdef = EcucModuleDef(short_name=module_name, definition_ref=base, ar_path=base)
    top_def = EcucContainerDef(
        short_name=top_name,
        definition_ref=f"{base}/{top_name}",
        lower_multiplicity=0,
        upper_multiplicity=-1,
    )
    sub_def = EcucContainerDef(
        short_name=sub_name,
        definition_ref=f"{base}/{top_name}/{sub_name}",
        lower_multiplicity=0,
        upper_multiplicity=-1,
    )
    for pname, ptype in params:
        sub_def.add_parameter(EcucParameterDef(
            short_name=pname,
            param_type=ptype,
            definition_ref=f"{base}/{top_name}/{sub_name}/{pname}",
        ))
    top_def.add_sub_container(sub_def)
    mdef.add_container(top_def)
    return mdef, top_def, sub_def


def _port_chip() -> ChipDefinition:
    chip = ChipDefinition(name="PortTestChip")
    chip.add_resource(GenericResourceDef(
        "gpio_port", "P00", "Port P00", {"port_index": 0, "pin_count": 2, "pins": [0, 1]}
    ))
    chip.add_resource(GenericResourceDef(
        "gpio_port", "P02", "Port P02", {"port_index": 2, "pin_count": 1, "pins": [0]}
    ))
    return chip


# ---------------------------------------------------------------------------
# F1: unselected resources must not be written
# ---------------------------------------------------------------------------


def test_f1_generate_mapping_none_keeps_backward_compat():
    mapper = GenericResourceMapper(_port_chip(), get_default_rule_loader())
    actions = mapper.generate_mapping("Port")
    paths = {a.container_path for a in actions}
    assert "PortConfigSet/PortContainer_P00" in paths
    assert "PortConfigSet/PortContainer_P02" in paths


def test_f1_all_disabled_generates_zero_actions():
    mapper = GenericResourceMapper(_port_chip(), get_default_rule_loader())
    actions = mapper.generate_mapping(
        "Port",
        {"P00": {"enable": False}, "P02": {"enable": False}},
    )
    assert actions == []


def test_f1_only_selected_port_p02_generates_only_p02_actions():
    mapper = GenericResourceMapper(_port_chip(), get_default_rule_loader())
    actions = mapper.generate_mapping(
        "Port",
        {"P00": {"enable": False}, "P02": {"enable": True}},
    )
    paths = {a.container_path for a in actions}
    assert "PortConfigSet/PortContainer_P02" in paths
    assert "PortConfigSet/PortContainer_P02/PortPin_P02_0" in paths
    assert not any("P00" in p for p in paths)


def test_f1_explicit_allowlist_excludes_omitted_resources():
    mapper = GenericResourceMapper(_port_chip(), get_default_rule_loader())
    actions = mapper.generate_mapping("Port", {"P02": {"enable": True}})
    paths = {a.container_path for a in actions}
    assert "PortConfigSet/PortContainer_P02" in paths
    assert not any("P00" in p for p in paths)


def test_f1_option_prefixed_resource_id_explicitly_disabled_does_not_overwrite():
    chip = ChipDefinition(name="GptOptChip")
    chip.add_resource(GenericResourceDef(
        "gpt_channel", "_option_A", "Option A", {"channel_id": 0}
    ))
    mdef, top_def, sub_def = _make_simple_def(
        "Gpt",
        "GptChannelConfigSet",
        "GptChannelConfiguration",
        params=[
            ("GptChannelId", EcucParameterType.INTEGER),
            ("GptChannelMode", EcucParameterType.STRING),
        ],
    )
    mgr = ConfigurationManager(mdef)
    top = mgr.create_container_instance(top_def, instance_name="GptChannelConfigSet")
    ch = mgr.create_container_instance(
        sub_def, parent=top, instance_name="GptChannelConfiguration__option_A"
    )
    mgr.set_parameter_value(ch, "GptChannelMode", "GPT_CH_MODE_ONESHOT")

    mapper = GenericResourceMapper(chip, get_default_rule_loader())
    actions = mapper.generate_mapping("Gpt", {"_option_A": {"enable": False}})
    assert actions == []

    result = GenericResourceMapper.apply_actions(actions, mgr)
    assert result.total == 0
    assert ch.parameter_values["GptChannelMode"].value == "GPT_CH_MODE_ONESHOT"


# ---------------------------------------------------------------------------
# F2: instance and definition identity consistency
# ---------------------------------------------------------------------------


def test_f2_same_name_different_def_conflict_blocks_create_and_set():
    mgr, root_def, _row_def, other_def = _make_neutral_manager()
    root = mgr.create_container_instance(root_def, instance_name="Root")
    other = mgr.create_container_instance(other_def, parent=root, instance_name="Row_A")
    mgr.set_parameter_value(other, "Val", "keep")

    chip = ChipDefinition(name="Neutral")
    chip.add_resource(GenericResourceDef("row_item", "A", "Item A", {"val": "overwritten"}))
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

    result = GenericResourceMapper.apply_actions(actions, mgr)
    assert other.parameter_values["Val"].value == "keep"
    assert [c.short_name for c in root.sub_containers] == ["Row_A"]
    assert root.sub_containers[0] is other
    assert result.applied == 0
    assert result.failed >= 1
    assert result.errors
    assert any("Other" in err["error"] or "conflict" in err["error"].lower() for err in result.errors)

    # Standalone SET_PARAMETER targeting Root/Row_A must also reject Other
    set_only = [a for a in actions if a.action_type == MappingActionType.SET_PARAMETER]
    set_res = GenericResourceMapper.apply_actions(set_only, mgr)
    assert other.parameter_values["Val"].value == "keep"
    assert set_res.applied == 0
    assert set_res.failed >= 1
    assert set_res.errors


def test_f2_multi_underscore_neutral_row_a_b():
    mgr, root_def, row_def, _other_def = _make_neutral_manager()
    root = mgr.create_container_instance(root_def, instance_name="Root")

    chip = ChipDefinition(name="Neutral")
    chip.add_resource(GenericResourceDef("row_item", "A_B", "Item A_B", {"val": "ok"}))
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

    result = GenericResourceMapper.apply_actions(actions, mgr)
    assert result.failed == 0
    assert result.applied == 2
    created = next(c for c in root.sub_containers if c.short_name == "Row_A_B")
    assert created.definition_ref.endswith("/Row")
    assert created.parameter_values["Val"].value == "ok"


def test_f2_real_tha6412_port_pin_p10_13_created_without_p10_12():
    chip = ChipDatabase()._load_chip_from_yaml(default_chips_dir() / "THA6412_BGA516.yaml")
    flat = flatten_ecu_resources(chip.ecu_resources)
    port_xdm = _repo_root() / "test_import_project/Def/plugins/Port_THA6_AS440/config/Port.xdm"
    mdef = EcucDefParser().parse_module_def_file(port_xdm)
    apply_chip_expressions(mdef, flat)

    mgr = ConfigurationManager(mdef)
    cfg_set = mgr.create_container_instance(mdef.containers["PortConfigSet"], instance_name="PortConfigSet")

    mapper = GenericResourceMapper(convert_legacy_chip(chip), get_default_rule_loader())
    actions = mapper.generate_mapping("Port", {"P10": {"enable": True}})
    result = GenericResourceMapper.apply_actions(actions, mgr)
    assert result.failed == 0

    p10 = next(c for c in cfg_set.sub_containers if c.short_name == "PortContainer_P10")
    pin_names = {p.short_name for p in p10.sub_containers}
    assert "PortPin_P10_13" in pin_names
    assert "PortPin_P10_12" not in pin_names
    pin_13 = next(p for p in p10.sub_containers if p.short_name == "PortPin_P10_13")
    assert pin_13.parameter_values["PortPinId"].value == 173


def test_f2_multi_underscore_dio_can_gpt_with_and_without_def_path():
    # Dio: DioChannel_P00_0
    dio_def, dio_cfg_def, dio_port_def = _make_simple_def("Dio", "DioConfig", "DioPort")
    dio_ch_def = EcucContainerDef(
        short_name="DioChannel",
        definition_ref="/Vendor/Dio/DioConfig/DioPort/DioChannel",
        lower_multiplicity=0,
        upper_multiplicity=-1,
    )
    dio_ch_def.add_parameter(EcucParameterDef(
        short_name="DioChannelId",
        param_type=EcucParameterType.INTEGER,
        definition_ref="/Vendor/Dio/DioConfig/DioPort/DioChannel/DioChannelId",
    ))
    dio_port_def.add_sub_container(dio_ch_def)

    for use_generated in (True, False):
        mgr = ConfigurationManager(dio_def)
        cfg = mgr.create_container_instance(dio_cfg_def, instance_name="DioConfig")
        port = mgr.create_container_instance(dio_port_def, parent=cfg, instance_name="DioPort_P00")
        if use_generated:
            chip = ChipDefinition(name="D")
            chip.add_resource(GenericResourceDef(
                "gpio_pin", "P00_0", "P00_0", {"port": "P00", "port_index": 0, "pin": 0}
            ))
            actions = GenericResourceMapper(chip, get_default_rule_loader()).generate_mapping("Dio")
        else:
            actions = [
                MappingAction(MappingActionType.CREATE_CONTAINER, "Dio", "DioConfig/DioPort_P00/DioChannel_P00_0"),
                MappingAction(MappingActionType.SET_PARAMETER, "Dio", "DioConfig/DioPort_P00/DioChannel_P00_0", "DioChannelId", 0),
            ]
        res = GenericResourceMapper.apply_actions(actions, mgr)
        assert res.failed == 0
        ch = next(c for c in port.sub_containers if c.short_name == "DioChannel_P00_0")
        assert ch.parameter_values["DioChannelId"].value == 0

    # Can: CanController_CAN_CONTROLLER_00
    can_def, can_cfg_def, can_ctrl_def = _make_simple_def(
        "Can", "CanConfigSet", "CanController",
        params=[("CanControllerId", EcucParameterType.INTEGER)],
    )
    for use_generated in (True, False):
        mgr = ConfigurationManager(can_def)
        cfg = mgr.create_container_instance(can_cfg_def, instance_name="CanConfigSet")
        if use_generated:
            chip = ChipDefinition(name="C")
            chip.add_resource(GenericResourceDef(
                "can_controller", "CAN_CONTROLLER_00", "CAN 00", {"controller_id": 7}
            ))
            actions = [
                a for a in GenericResourceMapper(chip, get_default_rule_loader()).generate_mapping("Can")
                if a.container_path == "CanConfigSet/CanController_CAN_CONTROLLER_00"
                and (a.action_type == MappingActionType.CREATE_CONTAINER or a.parameter_name == "CanControllerId")
            ]
        else:
            actions = [
                MappingAction(MappingActionType.CREATE_CONTAINER, "Can", "CanConfigSet/CanController_CAN_CONTROLLER_00"),
                MappingAction(MappingActionType.SET_PARAMETER, "Can", "CanConfigSet/CanController_CAN_CONTROLLER_00", "CanControllerId", 7),
            ]
        res = GenericResourceMapper.apply_actions(actions, mgr)
        assert res.failed == 0
        ctrl = next(c for c in cfg.sub_containers if c.short_name == "CanController_CAN_CONTROLLER_00")
        assert ctrl.parameter_values["CanControllerId"].value == 7

    # Gpt: GptChannelConfiguration__option_A
    gpt_def, gpt_cfg_def, _gpt_ch_def = _make_simple_def(
        "Gpt", "GptChannelConfigSet", "GptChannelConfiguration",
        params=[("GptChannelId", EcucParameterType.INTEGER)],
    )
    for use_generated in (True, False):
        mgr = ConfigurationManager(gpt_def)
        cfg = mgr.create_container_instance(gpt_cfg_def, instance_name="GptChannelConfigSet")
        if use_generated:
            chip = ChipDefinition(name="G")
            chip.add_resource(GenericResourceDef(
                "gpt_channel", "_option_A", "Opt A", {"channel_id": 3}
            ))
            actions = [
                a for a in GenericResourceMapper(chip, get_default_rule_loader()).generate_mapping("Gpt")
                if a.action_type == MappingActionType.CREATE_CONTAINER or a.parameter_name == "GptChannelId"
            ]
        else:
            actions = [
                MappingAction(MappingActionType.CREATE_CONTAINER, "Gpt", "GptChannelConfigSet/GptChannelConfiguration__option_A"),
                MappingAction(MappingActionType.SET_PARAMETER, "Gpt", "GptChannelConfigSet/GptChannelConfiguration__option_A", "GptChannelId", 3),
            ]
        res = GenericResourceMapper.apply_actions(actions, mgr)
        assert res.failed == 0
        ch = next(c for c in cfg.sub_containers if c.short_name == "GptChannelConfiguration__option_A")
        assert ch.parameter_values["GptChannelId"].value == 3


def test_f2_top_level_suffixed_container_root_a_created():
    mgr, root_def, _row_def, _other_def = _make_neutral_manager()
    mgr.create_container_instance(root_def, instance_name="Root_B")

    chip = ChipDefinition(name="Neutral")
    chip.add_resource(GenericResourceDef("root_item", "A", "Root A", {"val": "hello"}))
    rule = MappingRule(
        module="TestMod",
        resource_type="root_item",
        containers=[ContainerRule(
            path_template="Root_{resource.resource_id}",
            parameters=[ParameterMapping(name="RootVal", source="resource.properties.val")],
        )],
    )
    actions = GenericResourceMapper(chip, _make_rule_loader(rule)).generate_mapping("TestMod")
    result = GenericResourceMapper.apply_actions(actions, mgr)

    assert result.failed == 0
    assert result.applied == 2
    assert [c.short_name for c in mgr.configuration.containers] == ["Root_B", "Root_A"]
    root_a = mgr.configuration.containers[1]
    assert root_a.definition_ref.endswith("/Root")
    assert root_a.parameter_values["RootVal"].value == "hello"


def test_f2_top_level_multi_instance_exact_name_is_order_independent():
    chip = ChipDefinition(name="Neutral")
    chip.add_resource(GenericResourceDef("row_item", "A", "Item A", {"val": "ok"}))
    rule = MappingRule(
        module="TestMod",
        resource_type="row_item",
        containers=[ContainerRule(
            path_template="Root/Row_{resource.resource_id}",
            parameters=[ParameterMapping(name="Val", source="resource.properties.val")],
        )],
    )
    actions = GenericResourceMapper(chip, _make_rule_loader(rule)).generate_mapping("TestMod")

    for order in (["First", "Root"], ["Root", "First"]):
        mgr, root_def, _row_def, _other_def = _make_neutral_manager()
        created = {
            name: mgr.create_container_instance(root_def, instance_name=name)
            for name in order
        }
        result = GenericResourceMapper.apply_actions(actions, mgr)
        assert result.failed == 0, f"failed for order={order}: {result.errors}"
        assert result.applied == 2
        assert created["First"].sub_containers == []
        assert [c.short_name for c in created["Root"].sub_containers] == ["Row_A"]
        assert created["Root"].sub_containers[0].parameter_values["Val"].value == "ok"


def test_f2_top_level_multi_instance_ambiguity_is_rejected():
    mgr, root_def, _row_def, _other_def = _make_neutral_manager()
    first = mgr.create_container_instance(root_def, instance_name="First")
    second = mgr.create_container_instance(root_def, instance_name="Second")

    chip = ChipDefinition(name="Neutral")
    chip.add_resource(GenericResourceDef("row_item", "A", "Item A", {"val": "nope"}))
    rule = MappingRule(
        module="TestMod",
        resource_type="row_item",
        containers=[ContainerRule(
            path_template="Root/Row_{resource.resource_id}",
            parameters=[ParameterMapping(name="Val", source="resource.properties.val")],
        )],
    )
    actions = GenericResourceMapper(chip, _make_rule_loader(rule)).generate_mapping("TestMod")
    result = GenericResourceMapper.apply_actions(actions, mgr)

    assert first.sub_containers == []
    assert second.sub_containers == []
    assert result.applied == 0
    assert result.failed >= 1
    assert result.errors
    assert any("ambig" in err["error"].lower() for err in result.errors)


# ---------------------------------------------------------------------------
# Rework Round 1 regression tests (F2 strict identity, rollback, semantics)
# ---------------------------------------------------------------------------


def _make_overlap_manager():
    """TestMod with Root containing Row, Row_A, and Other."""
    import copy

    mgr, root_def, row_def, other_def = _make_neutral_manager()
    row_a_def = copy.deepcopy(row_def)
    row_a_def.short_name = "Row_A"
    row_a_def.definition_ref = f"{root_def.definition_ref}/Row_A"
    row_a_def.parameters["Val"].definition_ref = f"{row_a_def.definition_ref}/Val"
    root_def.add_sub_container(row_a_def)
    return mgr, root_def, row_def, row_a_def, other_def


def test_f2_explicit_full_def_path_conflict_and_invalid_rejected():
    mgr, root_def, row_def, row_a_def, _other_def = _make_overlap_manager()
    root = mgr.create_container_instance(root_def, instance_name="Root")
    existing = mgr.create_container_instance(row_a_def, parent=root, instance_name="Row_A_B")
    mgr.set_parameter_value(existing, "Val", "keep")

    explicit_abs = "/Vendor/TestMod/Root/Row"
    actions = [
        MappingAction(
            MappingActionType.CREATE_CONTAINER,
            "TestMod",
            "Root/Row_A_B",
            container_def_path=explicit_abs,
        ),
        MappingAction(
            MappingActionType.SET_PARAMETER,
            "TestMod",
            "Root/Row_A_B",
            "Val",
            "new",
            container_def_path=explicit_abs,
        ),
    ]
    res = GenericResourceMapper.apply_actions(actions, mgr)
    assert (res.applied, res.skipped, res.failed) == (0, 1, 1)
    assert existing.parameter_values["Val"].value == "keep"
    err = res.errors[0]["error"]
    assert "Root/Row_A_B" in err
    assert "/Vendor/TestMod/Root/Row" in err
    assert "/Vendor/TestMod/Root/Row_A" in err

    # Invalid / wrong-module explicit container_def_path must fail immediately, never fall back
    for bad_path in ("/Vendor/Alien/Root/Row", "/Vendor/TestMod/Root/NonExistent"):
        bad_actions = [
            MappingAction(
                MappingActionType.CREATE_CONTAINER,
                "TestMod",
                "Root/Row_A_B",
                container_def_path=bad_path,
            ),
            MappingAction(
                MappingActionType.SET_PARAMETER,
                "TestMod",
                "Root/Row_A_B",
                "Val",
                "new",
                container_def_path=bad_path,
            ),
        ]
        bad_res = GenericResourceMapper.apply_actions(bad_actions, mgr)
        assert bad_res.applied == 0
        assert bad_res.failed >= 1
        assert bad_res.skipped >= 1
        assert existing.parameter_values["Val"].value == "keep"
        assert bad_path in bad_res.errors[0]["error"]


def test_f2_cross_module_same_tail_and_wrong_branch_diagnostics():
    for bad_def_ref in ("/Vendor/Alien/Root/Row", "/Vendor/TestMod/Different/Row"):
        mgr, root_def, row_def, _other_def = _make_neutral_manager()
        root = mgr.create_container_instance(root_def, instance_name="Root")
        existing = mgr.create_container_instance(row_def, parent=root, instance_name="Row_Z")
        mgr.set_parameter_value(existing, "Val", "keep")
        existing.definition_ref = bad_def_ref

        chip = ChipDefinition(name="Neutral")
        chip.add_resource(GenericResourceDef("row_item", "Z", "Z", {"val": "new"}))
        rule = MappingRule(
            module="TestMod",
            resource_type="row_item",
            containers=[ContainerRule(
                path_template="Root/Row_{resource.resource_id}",
                parameters=[ParameterMapping(name="Val", source="resource.properties.val")],
            )],
        )
        actions = GenericResourceMapper(chip, _make_rule_loader(rule)).generate_mapping("TestMod")
        res = GenericResourceMapper.apply_actions(actions, mgr)

        assert (res.applied, res.skipped, res.failed) == (0, 1, 1)
        assert existing.parameter_values["Val"].value == "keep"
        err = res.errors[0]["error"]
        assert "/Vendor/TestMod/Root/Row" in err
        assert bad_def_ref in err
        assert "Row_Z" in err


def test_f2_create_observer_exception_rolls_back_and_blocks_dependent_set():
    mgr, root_def, _row_def, _other_def = _make_neutral_manager()
    root = mgr.create_container_instance(root_def, instance_name="Root")

    class OnceFailObserver:
        def __init__(self):
            self.fired = False

        def handle_update(self, _event, _data):
            if not self.fired:
                self.fired = True
                raise ValueError("post-insert observer")

    root.attach(OnceFailObserver())

    chip = ChipDefinition(name="Neutral")
    chip.add_resource(GenericResourceDef("row_item", "Z", "Z", {"val": "new"}))
    rule = MappingRule(
        module="TestMod",
        resource_type="row_item",
        containers=[ContainerRule(
            path_template="Root/Row_{resource.resource_id}",
            parameters=[ParameterMapping(name="Val", source="resource.properties.val")],
        )],
    )
    actions = GenericResourceMapper(chip, _make_rule_loader(rule)).generate_mapping("TestMod")
    res = GenericResourceMapper.apply_actions(actions, mgr)

    assert (res.applied, res.skipped, res.failed) == (0, 1, 1)
    assert root.sub_containers == []
    assert mgr.configuration.get_instance_by_path("/TestMod/Root/Row_Z") is None
    assert "post-insert observer" in res.errors[0]["error"]
    assert res.skip_reasons
    assert "Root/Row_Z" in res.skip_reasons[0]["container_path"]


def test_f2_custom_parent_and_static_prefix_templates_and_unhinted_set_semantics():
    chip = ChipDefinition(name="Neutral")
    chip.add_resource(GenericResourceDef("row_item", "Z", "Z", {"val": "new"}))

    # 1. Custom parent name 'Special' with template 'Special/Row_{resource.resource_id}'
    mgr1, root_def1, _row_def1, _other_def1 = _make_neutral_manager()
    special = mgr1.create_container_instance(root_def1, instance_name="Special")
    rule1 = MappingRule(
        module="TestMod",
        resource_type="row_item",
        containers=[ContainerRule(
            path_template="Special/Row_{resource.resource_id}",
            parameters=[ParameterMapping(name="Val", source="resource.properties.val")],
        )],
    )
    res1 = GenericResourceMapper.apply_actions(
        GenericResourceMapper(chip, _make_rule_loader(rule1)).generate_mapping("TestMod"),
        mgr1,
    )
    assert (res1.applied, res1.skipped, res1.failed) == (2, 0, 0)
    assert [c.short_name for c in special.sub_containers] == ["Row_Z"]
    assert special.sub_containers[0].parameter_values["Val"].value == "new"

    # 2. Static prefix templates 'Root/Row_B{id}' and 'Root/Row_B_{id}' (plus conflict check)
    for tpl, expected_name in (
        ("Root/Row_B{resource.resource_id}", "Row_BZ"),
        ("Root/Row_B_{resource.resource_id}", "Row_B_Z"),
    ):
        mgr2, root_def2, _row_def2, other_def2 = _make_neutral_manager()
        root2 = mgr2.create_container_instance(root_def2, instance_name="Root")
        rule2 = MappingRule(
            module="TestMod",
            resource_type="row_item",
            containers=[ContainerRule(
                path_template=tpl,
                parameters=[ParameterMapping(name="Val", source="resource.properties.val")],
            )],
        )
        acts2 = GenericResourceMapper(chip, _make_rule_loader(rule2)).generate_mapping("TestMod")
        res2 = GenericResourceMapper.apply_actions(acts2, mgr2)
        assert (res2.applied, res2.skipped, res2.failed) == (2, 0, 0)
        assert [c.short_name for c in root2.sub_containers] == [expected_name]
        assert root2.sub_containers[0].definition_ref.endswith("/Row")
        assert root2.sub_containers[0].parameter_values["Val"].value == "new"

        # Same-name different-def conflict MUST still be rejected
        mgr_c, root_dc, _row_dc, other_dc = _make_neutral_manager()
        root_c = mgr_c.create_container_instance(root_dc, instance_name="Root")
        other_c = mgr_c.create_container_instance(other_dc, parent=root_c, instance_name=expected_name)
        mgr_c.set_parameter_value(other_c, "Val", "keep")
        res_c = GenericResourceMapper.apply_actions(acts2, mgr_c)
        assert (res_c.applied, res_c.skipped, res_c.failed) == (0, 1, 1)
        assert other_c.parameter_values["Val"].value == "keep"

    # 3. Unhinted standalone SET on Row_A_B (def Row) when Row_A def also exists
    mgr3, root_def3, row_def3, _row_a_def3, _other_def3 = _make_overlap_manager()
    root3 = mgr3.create_container_instance(root_def3, instance_name="Root")
    row_ab = mgr3.create_container_instance(row_def3, parent=root3, instance_name="Row_A_B")
    mgr3.set_parameter_value(row_ab, "Val", "keep")
    res3 = GenericResourceMapper.apply_actions(
        [MappingAction(MappingActionType.SET_PARAMETER, "TestMod", "Root/Row_A_B", "Val", "new")],
        mgr3,
    )
    assert (res3.applied, res3.skipped, res3.failed) == (1, 0, 0)
    assert row_ab.parameter_values["Val"].value == "new"

    # 4. Unhinted standalone SET fallback_leaf must NOT rewrite Special
    mgr4, root_def4, row_def4, _other_def4 = _make_neutral_manager()
    root4 = mgr4.create_container_instance(root_def4, instance_name="Root")
    special_leaf = mgr4.create_container_instance(row_def4, parent=root4, instance_name="Special")
    mgr4.set_parameter_value(special_leaf, "Val", "keep")
    res4 = GenericResourceMapper.apply_actions(
        [MappingAction(MappingActionType.SET_PARAMETER, "TestMod", "Root/Row", "Val", "new")],
        mgr4,
    )
    assert (res4.applied, res4.skipped, res4.failed) == (0, 1, 0)
    assert special_leaf.parameter_values["Val"].value == "keep"
    assert res4.skip_reasons
    assert "Root/Row" in res4.skip_reasons[0]["container_path"]

    # 5. Unhinted CREATE under unique custom-named parent 'Special' (fallback_parent)
    leaf_def = EcucContainerDef(
        short_name="Leaf",
        definition_ref=f"{row_def4.definition_ref}/Leaf",
        lower_multiplicity=0,
        upper_multiplicity=-1,
    )
    row_def4.add_sub_container(leaf_def)
    res5 = GenericResourceMapper.apply_actions(
        [MappingAction(MappingActionType.CREATE_CONTAINER, "TestMod", "Root/Row/Leaf_A")],
        mgr4,
    )
    assert (res5.applied, res5.skipped, res5.failed) == (1, 0, 0)
    assert [c.short_name for c in special_leaf.sub_containers] == ["Leaf_A"]

    # 6. SET parameter errors include full container_path to distinguish failing instances
    row_b = mgr4.create_container_instance(row_def4, parent=root4, instance_name="Row_B")
    res6 = GenericResourceMapper.apply_actions(
        [
            MappingAction(MappingActionType.SET_PARAMETER, "TestMod", "Root/Special", "MissingField", "x"),
            MappingAction(MappingActionType.SET_PARAMETER, "TestMod", "Root/Row_B", "MissingField", "y"),
        ],
        mgr4,
    )
    assert res6.failed == 2
    assert "Root/Special" in res6.errors[0]["error"]
    assert "Root/Row_B" in res6.errors[1]["error"]
    assert row_b is not None


def test_f2_direct_api_none_unset_and_reference_semantics():
    # SET_PARAMETER(None) clears both STRING and INTEGER parameters
    mgr, root_def, row_def, other_def = _make_neutral_manager()
    row_def.add_parameter(EcucParameterDef(
        short_name="Num",
        param_type=EcucParameterType.INTEGER,
        definition_ref=f"{row_def.definition_ref}/Num",
    ))
    row_def.add_reference(EcucReferenceDef(
        short_name="Ref",
        definition_ref=f"{row_def.definition_ref}/Ref",
        destination_ref=other_def.definition_ref,
    ))
    row_def.add_reference(EcucReferenceDef(
        short_name="ForeignRef",
        definition_ref=f"{row_def.definition_ref}/ForeignRef",
        reference_kind="FOREIGN",
        destination_ref="",
    ))
    row_def.add_reference(EcucReferenceDef(
        short_name="InstRef",
        definition_ref=f"{row_def.definition_ref}/InstRef",
        reference_kind="INSTANCE",
        destination_ref="",
    ))
    root = mgr.create_container_instance(root_def, instance_name="Root")
    row = mgr.create_container_instance(row_def, parent=root, instance_name="Row_Z")
    target_ok = mgr.create_container_instance(other_def, parent=root, instance_name="Target")
    mgr.set_parameter_value(row, "Val", "hello")
    mgr.set_parameter_value(row, "Num", 42)

    unset_res = GenericResourceMapper.apply_actions(
        [
            MappingAction(MappingActionType.SET_PARAMETER, "TestMod", "Root/Row_Z", "Val", None),
            MappingAction(MappingActionType.SET_PARAMETER, "TestMod", "Root/Row_Z", "Num", None),
        ],
        mgr,
    )
    assert (unset_res.applied, unset_res.skipped, unset_res.failed) == (2, 0, 0)
    assert "Val" not in row.parameter_values
    assert "Num" not in row.parameter_values

    # Valid container reference resolves immediately and registers reverse ref
    ok_res = GenericResourceMapper.apply_actions(
        [MappingAction(MappingActionType.SET_REFERENCE, "TestMod", "Root/Row_Z", "Ref", target_ok.get_path())],
        mgr,
    )
    assert (ok_res.applied, ok_res.skipped, ok_res.failed) == (1, 0, 0)
    rv = row.reference_values["Ref"]
    assert rv.target is target_ok
    assert rv in target_ok.referenced_by

    # Incompatible resolved target (Root when only Other allowed) is rejected
    bad_res = GenericResourceMapper.apply_actions(
        [MappingAction(MappingActionType.SET_REFERENCE, "TestMod", "Root/Row_Z", "Ref", root.get_path())],
        mgr,
    )
    assert (bad_res.applied, bad_res.skipped, bad_res.failed) == (0, 0, 1)
    assert row.reference_values["Ref"].target is target_ok
    assert "Root/Row_Z" in bad_res.errors[0]["error"]
    assert target_ok.definition_ref in bad_res.errors[0]["error"]

    # Empty string clears reference and removes reverse ref
    clr_res = GenericResourceMapper.apply_actions(
        [MappingAction(MappingActionType.SET_REFERENCE, "TestMod", "Root/Row_Z", "Ref", "")],
        mgr,
    )
    assert (clr_res.applied, clr_res.skipped, clr_res.failed) == (1, 0, 0)
    assert "Ref" not in row.reference_values
    assert target_ok.referenced_by == []

    # Deferred unresolved reference succeeds with PATH_NOT_FOUND resolution_error
    def_res = GenericResourceMapper.apply_actions(
        [MappingAction(MappingActionType.SET_REFERENCE, "TestMod", "Root/Row_Z", "Ref", "/TestMod/Root/LaterTarget")],
        mgr,
    )
    assert (def_res.applied, def_res.skipped, def_res.failed) == (1, 0, 0)
    assert row.reference_values["Ref"].target is None
    assert row.reference_values["Ref"].resolution_error is not None

    # FOREIGN and INSTANCE preserve metadata without container validation
    fi_res = GenericResourceMapper.apply_actions(
        [
            MappingAction(MappingActionType.SET_REFERENCE, "TestMod", "Root/Row_Z", "ForeignRef", "/Ext/Impl"),
            MappingAction(MappingActionType.SET_REFERENCE, "TestMod", "Root/Row_Z", "InstRef", "/Ext/Swc/Port"),
        ],
        mgr,
    )
    assert (fi_res.applied, fi_res.skipped, fi_res.failed) == (2, 0, 0)
    assert row.reference_values["ForeignRef"].dest_type == "ECUC-FOREIGN-REFERENCE-DEF"
    assert row.reference_values["InstRef"].is_instance_reference is True

    # Missing reference fails with container path in diagnostic
    miss_res = GenericResourceMapper.apply_actions(
        [MappingAction(MappingActionType.SET_REFERENCE, "TestMod", "Root/Row_Z", "NoSuchRef", "/x")],
        mgr,
    )
    assert miss_res.failed == 1
    assert "Root/Row_Z" in miss_res.errors[0]["error"]


# ---------------------------------------------------------------------------
# Rework Round 2 TDD tests (Counterexamples 2, 3, and explicitness boundary)
# ---------------------------------------------------------------------------


def _make_rework2_ref_env():
    mgr, root_def, row_def, other_def = _make_neutral_manager()
    row_def.add_reference(EcucReferenceDef(
        short_name="R",
        definition_ref=f"{row_def.definition_ref}/R",
        destination_ref=other_def.definition_ref,
    ))
    root = mgr.create_container_instance(root_def, instance_name="Root")
    return mgr, root_def, row_def, other_def, root


def test_r2_dual_source_same_value_and_repeat_write_backlink_identity():
    from collections import Counter
    from types import SimpleNamespace
    from autosar_configurator.core.workspace_manager import WorkspaceProject

    mgr, _root_def, row_def, other_def, root = _make_rework2_ref_env()
    a = mgr.create_container_instance(row_def, parent=root, instance_name="Row_A")
    b = mgr.create_container_instance(row_def, parent=root, instance_name="Row_B")
    target = mgr.create_container_instance(other_def, parent=root, instance_name="Target")
    path = target.get_path()

    res = GenericResourceMapper.apply_actions(
        [
            MappingAction(MappingActionType.SET_REFERENCE, "TestMod", "Root/Row_A", "R", path),
            MappingAction(MappingActionType.SET_REFERENCE, "TestMod", "Root/Row_B", "R", path),
        ],
        mgr,
    )
    assert (res.applied, res.failed) == (2, 0)
    ra = a.reference_values["R"]
    rb = b.reference_values["R"]
    assert ra == rb
    assert ra is not rb
    assert ra.target is target and rb.target is target
    assert Counter(map(id, target.referenced_by)) == Counter([id(ra), id(rb)])

    # Rebuilding reverse reference index must preserve both distinct sources
    fake_proj = SimpleNamespace(module_managers={"TestMod": mgr})
    WorkspaceProject.build_reverse_reference_index(fake_proj)
    assert Counter(map(id, target.referenced_by)) == Counter([id(ra), id(rb)])

    # Clearing B must remove ONLY B's backlink, keeping A's intact
    clr = GenericResourceMapper.apply_actions(
        [MappingAction(MappingActionType.SET_REFERENCE, "TestMod", "Root/Row_B", "R", "")],
        mgr,
    )
    assert (clr.applied, clr.failed) == (1, 0)
    assert Counter(map(id, target.referenced_by)) == Counter([id(ra)])

    # Repeating identical write on A preserves the exact object and backlink
    rep = GenericResourceMapper.apply_actions(
        [MappingAction(MappingActionType.SET_REFERENCE, "TestMod", "Root/Row_A", "R", path)],
        mgr,
    )
    assert (rep.applied, rep.failed) == (1, 0)
    assert a.reference_values["R"] is ra
    assert Counter(map(id, target.referenced_by)) == Counter([id(ra)])

    # Setting B again restores [1, 1]
    re_b = GenericResourceMapper.apply_actions(
        [MappingAction(MappingActionType.SET_REFERENCE, "TestMod", "Root/Row_B", "R", path)],
        mgr,
    )
    assert (re_b.applied, re_b.failed) == (1, 0)
    rb2 = b.reference_values["R"]
    assert rb2 is not ra
    assert Counter(map(id, target.referenced_by)) == Counter([id(ra), id(rb2)])


def test_r2_real_tha6412_adc_mcu_cross_module_repeat_set_reference_backlink():
    from collections import Counter
    from autosar_configurator.core.workspace_manager import WorkspaceProject

    chip, flat = _load_tha6412_with_flat_local()
    adc_xdm = _repo_root() / "test_import_project/Def/plugins/Adc_THA6_AS440/config/Adc.xdm"
    mcu_xdm = _repo_root() / "test_import_project/Def/plugins/Mcu_THA6_AS440/config/Mcu.xdm"
    adc_def = EcucDefParser().parse_module_def_file(adc_xdm)
    mcu_def = EcucDefParser().parse_module_def_file(mcu_xdm)
    apply_chip_expressions(adc_def, flat)
    apply_chip_expressions(mcu_def, flat)

    proj = WorkspaceProject("CrossRefProj", _repo_root() / "dummy.dpa", format_version=8)
    adc_mgr = ConfigurationManager(adc_def)
    mcu_mgr = ConfigurationManager(mcu_def)
    adc_mgr.project_context = proj
    mcu_mgr.project_context = proj
    proj.module_managers = {"Adc": adc_mgr, "Mcu": mcu_mgr}

    mc = mcu_mgr.create_container_instance(mcu_def.containers["McuModuleConfiguration"], instance_name="McuModuleConfiguration")
    clk_cfg = mcu_mgr.create_container_instance(
        mcu_def.containers["McuModuleConfiguration"].sub_containers["McuClockSettingConfig"],
        parent=mc,
        instance_name="McuClockSettingConfig",
    )
    pll0 = mcu_mgr.create_container_instance(
        mcu_def.containers["McuModuleConfiguration"].sub_containers["McuClockSettingConfig"].sub_containers["McuClockReferencePoint"],
        parent=clk_cfg,
        instance_name="McuClockReferencePoint_PLL0",
    )

    adc_cfg_set = adc_mgr.create_container_instance(adc_def.containers["AdcConfigSet"], instance_name="AdcConfigSet")
    ref_name = "AdcAnalogClockSource"
    assert ref_name in adc_def.containers["AdcConfigSet"].references
    target_path = pll0.get_path()

    # Write the same valid cross-module reference twice
    res = GenericResourceMapper.apply_actions(
        [
            MappingAction(MappingActionType.SET_REFERENCE, "Adc", "AdcConfigSet", ref_name, target_path),
            MappingAction(MappingActionType.SET_REFERENCE, "Adc", "AdcConfigSet", ref_name, target_path),
        ],
        adc_mgr,
    )
    assert (res.applied, res.failed) == (2, 0)
    active_ref = adc_cfg_set.reference_values[ref_name]
    assert active_ref.target is pll0
    assert Counter(map(id, pll0.referenced_by)) == Counter([id(active_ref)])
    assert len(pll0.referenced_by) == 1
    assert chip is not None


def _load_tha6412_with_flat_local():
    chip = ChipDatabase()._load_chip_from_yaml(default_chips_dir() / "THA6412_BGA516.yaml")
    return chip, flatten_ecu_resources(chip.ecu_resources)


def test_r2_api_atomic_rollback_on_observer_exception():
    class OnceObserver:
        def __init__(self):
            self.fired = False

        def handle_update(self, _ev, _data):
            if not self.fired:
                self.fired = True
                raise RuntimeError("post-write test observer")

    def _setup_pair():
        mgr, _root_def, row_def, other_def, root = _make_rework2_ref_env()
        x = mgr.create_container_instance(row_def, parent=root, instance_name="Row_X")
        y = mgr.create_container_instance(row_def, parent=root, instance_name="Row_Y")
        old_t = mgr.create_container_instance(other_def, parent=root, instance_name="Before")
        new_t = mgr.create_container_instance(other_def, parent=root, instance_name="After")
        mgr.set_parameter_value(x, "Val", "old")
        mgr.set_parameter_value(y, "Val", "start")
        x.set_reference_value("R", old_t.get_path(), f"{row_def.definition_ref}/R")
        rv = x.reference_values["R"]
        rv.target = old_t
        old_t.referenced_by.append(rv)
        rv.is_modified = False
        root.is_modified = False
        x.is_modified = False
        y.is_modified = False
        return mgr, root, x, y, old_t, new_t, rv

    # 1. Single failing SET_PARAMETER
    mgr, _root, x, _y, _old, _new, _rv = _setup_pair()
    x.attach(OnceObserver())
    r1 = GenericResourceMapper.apply_actions(
        [MappingAction(MappingActionType.SET_PARAMETER, "TestMod", "Root/Row_X", "Val", "new")],
        mgr,
    )
    assert (r1.applied, r1.failed) == (0, 1)
    assert x.parameter_values["Val"].value == "old"
    assert x.is_modified is False

    # 2. Mixed: Y succeeds, X fails
    mgr, _root, x, y, _old, _new, _rv = _setup_pair()
    x.attach(OnceObserver())
    r2 = GenericResourceMapper.apply_actions(
        [
            MappingAction(MappingActionType.SET_PARAMETER, "TestMod", "Root/Row_Y", "Val", "end"),
            MappingAction(MappingActionType.SET_PARAMETER, "TestMod", "Root/Row_X", "Val", "new"),
        ],
        mgr,
    )
    assert (r2.applied, r2.failed) == (1, 1)
    assert y.parameter_values["Val"].value == "end"
    assert x.parameter_values["Val"].value == "old"
    assert x.is_modified is False

    # 3. Failing SET_PARAMETER(None) clear preserves key and old value
    mgr, _root, x, _y, _old, _new, _rv = _setup_pair()
    x.attach(OnceObserver())
    r3 = GenericResourceMapper.apply_actions(
        [MappingAction(MappingActionType.SET_PARAMETER, "TestMod", "Root/Row_X", "Val", None)],
        mgr,
    )
    assert (r3.applied, r3.failed) == (0, 1)
    assert "Val" in x.parameter_values
    assert x.parameter_values["Val"].value == "old"
    assert x.is_modified is False

    # 4. Failing SET_REFERENCE replace restores forward ref and old/new backlinks
    mgr, _root, x, _y, old_t, new_t, orig_rv = _setup_pair()
    x.attach(OnceObserver())
    r4 = GenericResourceMapper.apply_actions(
        [MappingAction(MappingActionType.SET_REFERENCE, "TestMod", "Root/Row_X", "R", new_t.get_path())],
        mgr,
    )
    assert (r4.applied, r4.failed) == (0, 1)
    assert x.reference_values["R"] is orig_rv
    assert orig_rv.value_ref == old_t.get_path()
    assert orig_rv.target is old_t
    assert old_t.referenced_by == [orig_rv]
    assert new_t.referenced_by == []
    assert x.is_modified is False

    # 5. Failing SET_REFERENCE clear restores ref and backlink
    mgr, _root, x, _y, old_t, _new, orig_rv = _setup_pair()
    x.attach(OnceObserver())
    r5 = GenericResourceMapper.apply_actions(
        [MappingAction(MappingActionType.SET_REFERENCE, "TestMod", "Root/Row_X", "R", "")],
        mgr,
    )
    assert (r5.applied, r5.failed) == (0, 1)
    assert x.reference_values["R"] is orig_rv
    assert orig_rv.target is old_t
    assert old_t.referenced_by == [orig_rv]
    assert x.is_modified is False

    # 6. Failing CREATE_CONTAINER rolls back tree, registry, and root dirty flag
    mgr, root, _x, _y, _old, _new, _rv = _setup_pair()
    root.attach(OnceObserver())
    r6 = GenericResourceMapper.apply_actions(
        [
            MappingAction(MappingActionType.CREATE_CONTAINER, "TestMod", "Root/Row_Z", container_def_path="Root/Row"),
            MappingAction(MappingActionType.SET_PARAMETER, "TestMod", "Root/Row_Z", "Val", "new", container_def_path="Root/Row"),
        ],
        mgr,
    )
    assert (r6.applied, r6.skipped, r6.failed) == (0, 1, 1)
    assert all(c.short_name != "Row_Z" for c in root.sub_containers)
    assert mgr.configuration.get_instance_by_path(f"{root.get_path()}/Row_Z") is None
    assert root.is_modified is False


def test_r2_mapping_action_explicit_def_path_flag_boundary():
    mgr, root_def, _row_def, _other_def = _make_neutral_manager()
    root = mgr.create_container_instance(root_def, instance_name="Root")

    # Auto-generated action sets container_def_path_explicit=False and resolves as template
    chip = ChipDefinition(name="Neutral")
    chip.add_resource(GenericResourceDef("row_item", "Z", "Z", {"val": "ok"}))
    rule = MappingRule(
        module="TestMod",
        resource_type="row_item",
        containers=[ContainerRule(
            path_template="Root/Row_B{resource.resource_id}",
            parameters=[ParameterMapping(name="Val", source="resource.properties.val")],
        )],
    )
    gen_actions = GenericResourceMapper(chip, _make_rule_loader(rule)).generate_mapping("TestMod")
    assert all(a.container_def_path_explicit is False for a in gen_actions)
    r_gen = GenericResourceMapper.apply_actions(gen_actions, mgr)
    assert (r_gen.applied, r_gen.failed) == (2, 0)
    assert any(c.short_name == "Row_BZ" for c in root.sub_containers)

    # Manually constructed action with BOTH container_def_path and matching path_template
    # MUST be treated as explicit and fail on unknown def 'Row_B'
    mgr2, root_def2, _row_def2, _other_def2 = _make_neutral_manager()
    root2 = mgr2.create_container_instance(root_def2, instance_name="Root")
    manual_actions = [
        MappingAction(
            MappingActionType.CREATE_CONTAINER,
            "TestMod",
            "Root/Row_BZ",
            container_def_path="Root/Row_B",
            path_template="Root/Row_B{resource.resource_id}",
        ),
        MappingAction(
            MappingActionType.SET_PARAMETER,
            "TestMod",
            "Root/Row_BZ",
            "Val",
            "nope",
            container_def_path="Root/Row_B",
            path_template="Root/Row_B{resource.resource_id}",
        ),
    ]
    r_man = GenericResourceMapper.apply_actions(manual_actions, mgr2)
    assert r_man.applied == 0
    assert r_man.failed >= 1
    assert root2.sub_containers == []
    assert "Row_B" in r_man.errors[0]["error"]


def test_review_subcontainer_placeholder_only_template_stays_template_mode():
    """Sub-container path_template starting with '{...}' must stay template mode, not explicit ''."""
    mod = EcucModuleDef("TestMod", definition_ref="/AUTOSAR/EcucDefs/TestMod")
    root_def = EcucContainerDef("Root", definition_ref="/AUTOSAR/EcucDefs/TestMod/Root")
    parent_def = EcucContainerDef("Parent", definition_ref="/AUTOSAR/EcucDefs/TestMod/Root/Parent")
    pin_def = EcucContainerDef(
        "Pin", definition_ref="/AUTOSAR/EcucDefs/TestMod/Root/Parent/Pin", upper_multiplicity=-1,
    )
    pin_def.add_parameter(EcucParameterDef(
        "Label", EcucParameterType.STRING,
        definition_ref="/AUTOSAR/EcucDefs/TestMod/Root/Parent/Pin/Label",
    ))
    parent_def.add_sub_container(pin_def)
    root_def.add_sub_container(parent_def)
    mod.add_container(root_def)

    mgr = ConfigurationManager(mod)
    root = mgr.create_container_instance(root_def, instance_name="Root")

    chip = ChipDefinition(name="T")
    chip.add_resource(GenericResourceDef(
        "gpio_port", "P0", "P0", {"pins": ["Pin_0", "Pin_1"]},
    ))
    rule = MappingRule(
        module="TestMod",
        resource_type="gpio_port",
        containers=[ContainerRule(
            path_template="Root/Parent_{resource.resource_id}",
            sub_containers=[ContainerRule(
                path_template="{pin}",
                iterate="resource.properties.pins",
                iterate_var="pin",
                parameters=[ParameterMapping(name="Label", transform="pin")],
            )],
        )],
    )
    actions = GenericResourceMapper(chip, _make_rule_loader(rule)).generate_mapping("TestMod")
    sub_actions = [a for a in actions if "Pin_" in a.container_path]
    assert sub_actions
    for a in sub_actions:
        mode, _, _ = GenericResourceMapper._classify_action_def_mode(
            a.container_def_path, a.path_template, a.container_def_path_explicit
        )
        assert mode == "template"
        assert a.container_def_path == "Root/Parent/"

    res = GenericResourceMapper.apply_actions(actions, mgr)
    assert (res.applied, res.failed, res.skipped) == (5, 0, 0)
    parent = next(c for c in root.sub_containers if c.short_name == "Parent_P0")
    assert sorted(c.short_name for c in parent.sub_containers) == ["Pin_0", "Pin_1"]
    assert all(c.parameter_values["Label"].value == c.short_name for c in parent.sub_containers)


def test_review_unregister_instance_checks_identity():
    """_unregister_instance must not evict a different container occupying the same path."""
    from autosar_configurator.core.model.configuration_model import EcucContainerValue

    mgr, root_def, row_def, _other_def = _make_neutral_manager()
    root = mgr.create_container_instance(root_def, instance_name="Root")
    live = mgr.create_container_instance(row_def, parent=root, instance_name="Row_0")
    impostor = EcucContainerValue("Row_0", row_def.definition_ref, parent=root, module_name="TestMod")

    mgr.configuration._unregister_instance(impostor)
    assert mgr.configuration.get_instance_by_path(live.get_path()) is live
    mgr.configuration._unregister_instance(live)
    assert mgr.configuration.get_instance_by_path(live.get_path()) is None
