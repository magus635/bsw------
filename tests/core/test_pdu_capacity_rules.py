"""Tests for the recovered PDU capacity validation rules.

Covers the ``PduIdTypeEnumValidator`` / ``PduLengthTypeEnumValidator`` behavior
recovered from ``EcuC_AsrEcuC`` bytecode:

* PDU ID: maximum handle across the queried modules drives UINT8/UINT16;
* PDU length: maximum ``EcucPduCollection/Pdu/PduLength`` drives UINT8/UINT16/UINT32;
* too-small types are errors, too-wide types are improvements only when the
  configuration is not post-build-loadable;
* suggestions never modify the configuration.
"""

from __future__ import annotations

from copy import deepcopy

import pytest

from autosar_configurator.core.model.configuration_model import (
    EcucContainerValue,
    EcucModuleConfiguration,
)
from autosar_configurator.core.model.definition_model import EcucModuleDef
from autosar_configurator.core.rules.pdu_capacity_rules import (
    PduIdTypeValidationRule,
    PduLengthTypeValidationRule,
)
from autosar_configurator.core.validation_engine import ValidationSeverity


def _add_container(cfg, name, def_ref, parent=None):
    c = EcucContainerValue(name, def_ref, "ECUC-PARAM-CONF-CONTAINER-DEF")
    if parent is not None:
        parent.add_sub_container(c)
    else:
        cfg.add_container(c)
    return c


def _add_param(container, name, value, def_ref=None):
    container.set_parameter_value(
        name, value, def_ref or f"{container.definition_ref}/{name}"
    )


class _FakeModuleManager:
    def __init__(self, configuration):
        self.configuration = configuration


class _FakeProject:
    """Minimal project_context with a module_managers dict."""

    def __init__(self):
        self.module_managers = {}


def _make_project(*, pdu_id="UINT16", pdu_len="UINT32",
                  handles=(), lengths=(), variant="VARIANT-PRE-COMPILE"):
    proj = _FakeProject()

    ecuc_cfg = EcucModuleConfiguration("EcuC", "/MICROSAR/EcuC")
    coll = _add_container(ecuc_cfg, "EcucPduCollection", "/MICROSAR/EcuC/EcucPduCollection")
    _add_param(coll, "PduIdTypeEnum", pdu_id)
    _add_param(coll, "PduLengthTypeEnum", pdu_len)
    for idx, length in enumerate(lengths):
        pdu = _add_container(ecuc_cfg, f"Pdu_{idx}", "/MICROSAR/EcuC/EcucPduCollection/Pdu", parent=coll)
        _add_param(pdu, "PduLength", length)
    ecuc_cfg.implementation_config_variant = variant
    proj.module_managers["EcuC"] = _FakeModuleManager(ecuc_cfg)

    # Cross-module handles: use CanIf as the carrier module.
    if handles:
        canif_cfg = EcucModuleConfiguration("CanIf", "/MICROSAR/CanIf")
        cfg_el = _add_container(canif_cfg, "CanIfInitCfg", "/MICROSAR/CanIf/CanIfInitCfg")
        for idx, h in enumerate(handles):
            pdu_cfg = _add_container(
                canif_cfg, f"CanIfRxPduCfg_{idx}",
                "/MICROSAR/CanIf/CanIfInitCfg/CanIfRxPduCfg", parent=cfg_el,
            )
            _add_param(pdu_cfg, "CanIfRxPduId", h)
        proj.module_managers["CanIf"] = _FakeModuleManager(canif_cfg)

    return proj, ecuc_cfg


def _run(proj, rule_cls):
    cfg = proj.module_managers["EcuC"].configuration
    result = rule_cls().validate(EcucModuleDef("EcuC", "/MICROSAR/EcuC"), cfg, project_context=proj)
    return result


def _severity_names(result):
    return [m.severity.value for m in result.messages]


# --- PDU ID capacity --------------------------------------------------------


def test_id_uint8_with_handle_256_is_error():
    proj, _ = _make_project(pdu_id="UINT8", handles=[256])
    result = _run(proj, PduIdTypeValidationRule)
    assert [m.severity for m in result.messages] == [ValidationSeverity.ERROR]
    assert result.messages[0].parameter_name == "PduIdTypeEnum"
    assert "256" in result.messages[0].message


def test_id_uint8_with_handle_255_is_ok():
    proj, _ = _make_project(pdu_id="UINT8", handles=[255])
    result = _run(proj, PduIdTypeValidationRule)
    assert result.messages == []


def test_id_uint16_with_small_handles_is_improvement():
    proj, _ = _make_project(pdu_id="UINT16", handles=[10, 255])
    result = _run(proj, PduIdTypeValidationRule)
    assert [m.severity for m in result.messages] == [ValidationSeverity.WARNING]
    assert "UINT8" in result.messages[0].suggested_fix


def test_id_uint16_loadable_suppresses_improvement():
    proj, _ = _make_project(pdu_id="UINT16", handles=[10], variant="VARIANT-POST-BUILD-LOADABLE")
    result = _run(proj, PduIdTypeValidationRule)
    assert result.messages == []


def test_id_uint16_with_handle_256_is_ok():
    proj, _ = _make_project(pdu_id="UINT16", handles=[256])
    result = _run(proj, PduIdTypeValidationRule)
    assert result.messages == []


def test_id_no_handles_no_diagnostic():
    proj, _ = _make_project(pdu_id="UINT8", handles=[])
    result = _run(proj, PduIdTypeValidationRule)
    assert result.messages == []


def test_id_cross_module_max_used_not_any_single():
    # Two handles: 300 in one module, 10 in another -> UINT8 must fail (max 300).
    proj, _ = _make_project(pdu_id="UINT8", handles=[300, 10])
    result = _run(proj, PduIdTypeValidationRule)
    assert [m.severity for m in result.messages] == [ValidationSeverity.ERROR]


# --- PDU length capacity ----------------------------------------------------


def test_len_uint8_with_length_256_is_error():
    proj, _ = _make_project(pdu_len="UINT8", lengths=[256])
    result = _run(proj, PduLengthTypeValidationRule)
    assert [m.severity for m in result.messages] == [ValidationSeverity.ERROR]


def test_len_uint8_with_length_255_is_ok():
    proj, _ = _make_project(pdu_len="UINT8", lengths=[255])
    result = _run(proj, PduLengthTypeValidationRule)
    assert result.messages == []


def test_len_uint16_with_length_65535_is_ok():
    proj, _ = _make_project(pdu_len="UINT16", lengths=[65535])
    result = _run(proj, PduLengthTypeValidationRule)
    assert result.messages == []


def test_len_uint16_with_length_65536_is_error():
    proj, _ = _make_project(pdu_len="UINT16", lengths=[65536])
    result = _run(proj, PduLengthTypeValidationRule)
    assert [m.severity for m in result.messages] == [ValidationSeverity.ERROR]
    assert "UINT32" in result.messages[0].suggested_fix


def test_len_uint16_with_small_length_is_improvement():
    proj, _ = _make_project(pdu_len="UINT16", lengths=[10])
    result = _run(proj, PduLengthTypeValidationRule)
    assert [m.severity for m in result.messages] == [ValidationSeverity.WARNING]
    assert "UINT8" in result.messages[0].suggested_fix


def test_len_uint16_loadable_suppresses_improvement():
    proj, _ = _make_project(pdu_len="UINT16", lengths=[10], variant="VARIANT-POST-BUILD-LOADABLE")
    result = _run(proj, PduLengthTypeValidationRule)
    assert result.messages == []


def test_len_max_over_all_pdus():
    proj, _ = _make_project(pdu_len="UINT16", lengths=[10, 700])
    result = _run(proj, PduLengthTypeValidationRule)
    assert result.messages == []


def test_len_max_over_all_pdus_overflow_is_error():
    proj, _ = _make_project(pdu_len="UINT8", lengths=[300])
    result = _run(proj, PduLengthTypeValidationRule)
    assert [m.severity for m in result.messages] == [ValidationSeverity.ERROR]


def test_len_no_pdus_no_diagnostic():
    proj, _ = _make_project(pdu_len="UINT16", lengths=[])
    result = _run(proj, PduLengthTypeValidationRule)
    assert result.messages == []


def _add_cantp(proj, direction="Rx"):
    cfg = EcucModuleConfiguration("CanTp", "/Supplier/CanTp")
    proj.module_managers["CanTp"] = _FakeModuleManager(cfg)
    name = f"CanTp{direction}NSdu"
    return _put_definition_value(cfg, f"CanTpConfig/CanTpChannel/{name}/{name}Id", 0)


@pytest.mark.parametrize("direction", ["Rx", "Tx"])
@pytest.mark.parametrize("pdu_len", ["UINT8", "UINT16", "UINT32"])
def test_cantp_segmented_length_is_not_limited_to_frame_length(direction, pdu_len):
    proj, _ = _make_project(pdu_len=pdu_len, lengths=[8, 64])
    _add_cantp(proj, direction)
    result = _run(proj, PduLengthTypeValidationRule)
    if pdu_len == "UINT16":
        assert result.messages == []
        return
    message, = result.messages
    assert message.severity == (ValidationSeverity.ERROR if pdu_len == "UINT8" else ValidationSeverity.WARNING)
    assert "CanTp" in message.message
    assert "UINT16" in message.message
    assert "maximum=64" in message.details
    assert message.suggested_fix == "Set PduLengthTypeEnum to UINT16."
    assert message.culprit_path.startswith("/CanTp/")


def test_cantp_sdu_must_be_in_a_declared_variant_and_have_the_right_definition():
    proj, _ = _make_project(pdu_len="UINT16", lengths=[8])
    sdu = _add_cantp(proj)
    sdu.variant = "B"
    proj.variants = ["A"]
    assert "UINT8" in _run(proj, PduLengthTypeValidationRule).warnings[0].suggested_fix
    proj.variants.append("B")
    assert _run(proj, PduLengthTypeValidationRule).messages == []
    sdu.definition_ref = "/Supplier/CanTp/Other/CanTpRxNSdu"
    assert "UINT8" in _run(proj, PduLengthTypeValidationRule).warnings[0].suggested_fix


def test_cantp_loadable_suppresses_only_improvement():
    for pdu_len in ("UINT8", "UINT32"):
        proj, _ = _make_project(pdu_len=pdu_len, lengths=[8], variant="VARIANT-POST-BUILD-LOADABLE")
        _add_cantp(proj)
        result = _run(proj, PduLengthTypeValidationRule)
        assert not result.warnings
        assert len(result.errors) == (1 if pdu_len == "UINT8" else 0)


@pytest.mark.parametrize("pdu_len", ["UINT8", "UINT16", "UINT32"])
def test_cantp_does_not_cap_larger_variant_lengths(pdu_len):
    proj, cfg = _make_project(pdu_len=pdu_len, lengths=[8])
    _add_cantp(proj)
    pdu = cfg.containers[0].sub_containers[0]
    cfg.variant_overrides = {"B": {f"{pdu.get_path()}.PduLength": 65536}}
    result = _run(proj, PduLengthTypeValidationRule)
    if pdu_len == "UINT32":
        assert result.messages == []
        return
    message, = result.errors
    assert "UINT32" in message.message
    assert "UINT32" in message.suggested_fix
    assert message.culprit_path == "/EcuC/EcucPduCollection/Pdu_0.PduLength"


# --- suggestions do not modify configuration --------------------------------


def test_rules_do_not_modify_configuration():
    proj, ecuc_cfg = _make_project(
        pdu_id="UINT8", pdu_len="UINT8", handles=[300], lengths=[400]
    )
    id_before = ecuc_cfg.containers[0].parameter_values["PduIdTypeEnum"].value
    len_before = ecuc_cfg.containers[0].parameter_values["PduLengthTypeEnum"].value
    _run(proj, PduIdTypeValidationRule)
    _run(proj, PduLengthTypeValidationRule)
    assert ecuc_cfg.containers[0].parameter_values["PduIdTypeEnum"].value == id_before
    assert ecuc_cfg.containers[0].parameter_values["PduLengthTypeEnum"].value == len_before


def _put_definition_value(cfg, path, value):
    """Build a real nested instance tree for a module-relative definition path."""
    parts = path.split("/")
    parent = None
    for i, name in enumerate(parts[:-1]):
        ref = f"/Supplier/{cfg.short_name}/{'/'.join(parts[:i + 1])}"
        children = cfg.containers if parent is None else parent.sub_containers
        container = next((c for c in children if c.definition_ref == ref), None)
        if container is None:
            container = _add_container(cfg, f"{name}_0", ref, parent=parent)
        parent = container
    _add_param(parent, parts[-1], value, f"/Supplier/{cfg.short_name}/{path}")
    return parent


from autosar_configurator.core.rules.pdu_capacity_queries import PDU_HANDLE_QUERIES

# CDD container and DoIP reference selections are not numerical parameters.
_NUMERIC_QUERIES = [
    (module, path)
    for module, paths in PDU_HANDLE_QUERIES.items()
    for path in paths
    if module != "DoIP" and not path.endswith(("CddComIfUpperLayerRxPdu", "CddComIfUpperLayerTxPdu"))
]


@pytest.mark.parametrize("module,path", _NUMERIC_QUERIES)
def test_every_recovered_numeric_handle_query(module, path):
    project, _ = _make_project(pdu_id="UINT8")
    cfg = EcucModuleConfiguration(module, f"/Supplier/{module}")
    project.module_managers[module] = _FakeModuleManager(cfg)
    _put_definition_value(cfg, path, 256)
    result = _run(project, PduIdTypeValidationRule)
    assert len(result.errors) == 1
    assert result.errors[0].diagnostic_code == "TOO_SMALL_PDUID_TYPE_ERROR"


def test_same_parameter_name_in_wrong_scope_is_ignored():
    project, _ = _make_project(pdu_id="UINT8", handles=[255])
    cfg = project.module_managers["CanIf"].configuration
    wrong = _add_container(cfg, "Wrong", "/Supplier/CanIf/Other/CanIfRxPduCfg")
    _add_param(wrong, "CanIfRxPduId", 999)
    assert _run(project, PduIdTypeValidationRule).messages == []


def test_definition_from_another_module_is_not_a_query_match():
    project, _ = _make_project(pdu_id="UINT8", handles=[256])
    container = project.module_managers["CanIf"].configuration.containers[0].sub_containers[0]
    container.definition_ref = "/Supplier/Other/CanIfInitCfg/CanIfRxPduCfg"
    container.parameter_values["CanIfRxPduId"].definition_ref = container.definition_ref + "/CanIfRxPduId"
    assert _run(project, PduIdTypeValidationRule).messages == []


def test_wrong_parameter_definition_in_correct_container_is_ignored():
    project, _ = _make_project(pdu_id="UINT8", handles=[255])
    cfg = project.module_managers["CanIf"].configuration
    container = cfg.containers[0].sub_containers[0]
    container.parameter_values["CanIfRxPduId"].definition_ref = "/Supplier/CanIf/Other/CanIfRxPduId"
    container.parameter_values["CanIfRxPduId"].value = 999
    assert _run(project, PduIdTypeValidationRule).messages == []


def test_reference_and_selected_container_do_not_contribute_handles():
    project, _ = _make_project(pdu_id="UINT8")
    doip = EcucModuleConfiguration("DoIP", "/Supplier/DoIP")
    cdd = EcucModuleConfiguration("Cdd", "/Supplier/Cdd")
    project.module_managers.update(DoIP=_FakeModuleManager(doip), Cdd=_FakeModuleManager(cdd))
    container = _put_definition_value(doip, PDU_HANDLE_QUERIES["DoIP"][0], 999)
    container.parameter_values["DoIPPduRRxPduRef"].dest_type = "ECUC-REFERENCE-DEF"
    _put_definition_value(cdd, PDU_HANDLE_QUERIES["Cdd"][0] + "/CddComIfHandleId", 999)
    assert _run(project, PduIdTypeValidationRule).messages == []


def test_multiple_same_leaf_queries_are_not_overwritten():
    project, _ = _make_project(pdu_id="UINT8")
    cdd = EcucModuleConfiguration("Cdd", "/Supplier/Cdd")
    project.module_managers["Cdd"] = _FakeModuleManager(cdd)
    _put_definition_value(cdd, PDU_HANDLE_QUERIES["Cdd"][2], 256)
    _put_definition_value(cdd, PDU_HANDLE_QUERIES["Cdd"][3], 1)
    assert len(_run(project, PduIdTypeValidationRule).errors) == 1


@pytest.mark.parametrize("value", [None, True, False, 256.5, "256.5", "not-an-integer"])
def test_invalid_numeric_candidates_are_left_to_type_validation(value):
    project, _ = _make_project(pdu_id="UINT8", handles=[value], pdu_len="UINT8", lengths=[value])
    assert _run(project, PduIdTypeValidationRule).messages == []
    assert _run(project, PduLengthTypeValidationRule).messages == []


@pytest.mark.parametrize("value", ["0256", "0x100", " 256 "])
def test_decimal_and_hexadecimal_handles(value):
    project, _ = _make_project(pdu_id="UINT8", handles=[value])
    assert len(_run(project, PduIdTypeValidationRule).errors) == 1


@pytest.mark.parametrize("variant", ["VARIANT-POST-BUILD-SELECTABLE", "VariantPostBuildSelectable"])
def test_selectable_does_not_suppress_improvements(variant):
    project, _ = _make_project(pdu_id="UINT16", handles=[255], pdu_len="UINT16", lengths=[255], variant=variant)
    for rule in (PduIdTypeValidationRule, PduLengthTypeValidationRule):
        result = _run(project, rule)
        assert result.is_valid
        assert len(result.warnings) == 1
        assert result.warnings[0].diagnostic_category == "improvement"


def test_active_variant_handle_override_is_used():
    project, _ = _make_project(pdu_id="UINT8", handles=[255])
    project.active_variant = "B"
    cfg = project.module_managers["CanIf"].configuration
    container = cfg.containers[0].sub_containers[0]
    cfg.variant_overrides = {"B": {f"{container.get_path()}.CanIfRxPduId": 256}}
    assert len(_run(project, PduIdTypeValidationRule).errors) == 1
    project.active_variant = "Default"
    assert _run(project, PduIdTypeValidationRule).messages == []


def test_length_uses_maximum_from_other_variant_and_invariant_type():
    project, cfg = _make_project(pdu_len="UINT8", lengths=[10])
    project.variants = ["Default", "A", "B"]
    project.active_variant = "B"
    pdu = cfg.containers[0].sub_containers[0]
    cfg.variant_overrides = {
        "A": {f"{pdu.get_path()}.PduLength": 65536, "EcucPduCollection.PduLengthTypeEnum": "UINT32"},
        "B": {f"{pdu.get_path()}.PduLength": 10},
    }
    before = deepcopy(cfg.variant_overrides)
    result = _run(project, PduLengthTypeValidationRule)
    assert len(result.errors) == 1
    # Preserve the observed supplier message/repair discrepancy, not an invented fix.
    assert "configured to UINT16" in result.errors[0].message
    assert "65536" in result.errors[0].message
    assert result.errors[0].suggested_fix == "Set PduLengthTypeEnum to UINT32."
    assert cfg.variant_overrides == before
    assert cfg.containers[0].parameter_values["PduLengthTypeEnum"].value == "UINT8"


def test_declared_variant_views_exclude_orphan_override_layers():
    project, cfg = _make_project(pdu_len="UINT8", lengths=[10])
    project.variants = ["Default", "A"]
    pdu = cfg.containers[0].sub_containers[0]
    cfg.variant_overrides = {"Orphan": {f"{pdu.get_path()}.PduLength": 99999}}
    assert _run(project, PduLengthTypeValidationRule).messages == []


def test_variant_views_do_not_include_unselected_base_value():
    project, cfg = _make_project(pdu_len="UINT8", lengths=[99999])
    project.variants = ["A", "B"]
    pdu = cfg.containers[0].sub_containers[0]
    cfg.variant_overrides = {
        "A": {f"{pdu.get_path()}.PduLength": 255},
        "B": {f"{pdu.get_path()}.PduLength": 254},
    }
    assert _run(project, PduLengthTypeValidationRule).messages == []


def test_variant_tagged_instances_are_aggregated():
    project, cfg = _make_project(pdu_len="UINT8", lengths=[10, 256])
    project.variants = ["A", "B"]
    project.active_variant = "A"
    cfg.containers[0].sub_containers[0].variant = "A"
    cfg.containers[0].sub_containers[1].variant = "B"
    assert len(_run(project, PduLengthTypeValidationRule).errors) == 1


def test_pdu_in_unrelated_scope_is_ignored():
    project, cfg = _make_project(pdu_len="UINT8", lengths=[255])
    other = _add_container(cfg, "OtherPdu", "/Supplier/EcuC/EcucGeneral/Pdu")
    _add_param(other, "PduLength", 99999)
    assert _run(project, PduLengthTypeValidationRule).messages == []


@pytest.mark.parametrize("rule", [PduIdTypeValidationRule, PduLengthTypeValidationRule])
def test_rules_only_run_on_the_ecuc_anchor(rule):
    project, cfg = _make_project(pdu_id="UINT8", handles=[256], pdu_len="UINT8", lengths=[256])
    other = project.module_managers["CanIf"].configuration
    assert rule().validate(EcucModuleDef("CanIf", "/Supplier/CanIf"), other, project).messages == []
    cfg.short_name = "EcuCInstanceAlias"
    assert len(rule().validate(EcucModuleDef("EcuC", "/Supplier/EcuC"), cfg, project).errors) == 1


def test_missing_collection_and_type_do_not_invent_capacity_values():
    project, cfg = _make_project(pdu_id=None, pdu_len=None, handles=[256], lengths=[256])
    for rule in (PduIdTypeValidationRule, PduLengthTypeValidationRule):
        assert _run(project, rule).messages == []
    cfg.containers.clear()
    for rule in (PduIdTypeValidationRule, PduLengthTypeValidationRule):
        assert _run(project, rule).messages == []


@pytest.mark.parametrize("dest_type", [
    "ECUC-STRING-PARAM-DEF", "ECUC-ENUMERATION-PARAM-DEF",
    "ECUC-BOOLEAN-PARAM-DEF", "ECUC-FUNCTION-NAME-DEF", "ECUC-REFERENCE-DEF",
])
def test_non_numeric_parameter_types_cannot_create_capacity_errors(dest_type):
    project, cfg = _make_project(pdu_id="UINT8", handles=["256"], pdu_len="UINT8", lengths=["256"])
    handle = project.module_managers["CanIf"].configuration.containers[0].sub_containers[0]
    handle.parameter_values["CanIfRxPduId"].dest_type = dest_type
    cfg.containers[0].sub_containers[0].parameter_values["PduLength"].dest_type = dest_type
    assert _run(project, PduIdTypeValidationRule).messages == []
    assert _run(project, PduLengthTypeValidationRule).messages == []


def test_declared_numeric_parameter_with_integer_text_is_checked():
    project, cfg = _make_project(pdu_id="UINT8", handles=["0256"], pdu_len="UINT8", lengths=["0256"])
    handle = project.module_managers["CanIf"].configuration.containers[0].sub_containers[0]
    handle.parameter_values["CanIfRxPduId"].dest_type = "ECUC-INTEGER-PARAM-DEF"
    cfg.containers[0].sub_containers[0].parameter_values["PduLength"].dest_type = "ECUC-INTEGER-PARAM-DEF"
    assert len(_run(project, PduIdTypeValidationRule).errors) == 1
    assert len(_run(project, PduLengthTypeValidationRule).errors) == 1


def test_indexed_handle_values_and_overrides_remain_distinct():
    from autosar_configurator.core.model.configuration_model import EcucParameterValue
    project, _ = _make_project(pdu_id="UINT8", handles=[1])
    project.active_variant = "A"
    cfg = project.module_managers["CanIf"].configuration
    container = cfg.containers[0].sub_containers[0]
    original = container.parameter_values.pop("CanIfRxPduId")
    container.multi_parameter_values["CanIfRxPduId"] = [
        EcucParameterValue(original.definition_ref, 1, index=0),
        EcucParameterValue(original.definition_ref, 2, index=1),
    ]
    cfg.variant_overrides = {"A": {f"{container.get_path()}.CanIfRxPduId[1]": 256}}
    assert len(_run(project, PduIdTypeValidationRule).errors) == 1
    project.active_variant = "Default"
    assert _run(project, PduIdTypeValidationRule).messages == []


def test_default_validation_engine_registers_both_capacity_rules():
    from autosar_configurator.core.validation_engine import ValidationEngine
    project, cfg = _make_project(pdu_id="UINT8", handles=[256], pdu_len="UINT8", lengths=[256])
    engine = ValidationEngine(EcucModuleDef("EcuC", "/Supplier/EcuC"), cfg, project)
    engine.register_default_rules()
    names = [r.name for r in engine.rules]
    assert names.count("PduIdTypeCapacity") == names.count("PduLengthTypeCapacity") == 1
    result = engine.validate()
    capacity_errors = [m for m in result.errors if m.rule_name in ("PduIdTypeCapacity", "PduLengthTypeCapacity")]
    assert len(capacity_errors) == 2
