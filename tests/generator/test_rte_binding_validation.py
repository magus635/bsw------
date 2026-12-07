"""Binding-combination validation, error-priority helpers, and UNCONNECTED edge cases."""

from autosar_configurator.generator.rte.model import (
    RteMeta,
    RteProjectModel,
    SwcComponentModel,
    SwcDataEndpointModel,
)
from autosar_configurator.generator.rte.renderers_phase23 import (
    _get_error_priority,
    _validate_binding_combination,
    _worse_or_equal_error,
    render_rte_osapp_c,
    render_swc_h,
)


def _ep(**kwargs) -> SwcDataEndpointModel:
    base = dict(
        component_name="Test",
        swc_type_name="TestSwc",
        port_name="Pp1",
        data_element_name="Val",
        direction="TX",
    )
    base.update(kwargs)
    return SwcDataEndpointModel(**base)


# ---------------------------------------------------------------------------
# 1. Binding combination validation
# ---------------------------------------------------------------------------

def test_validate_flags_unconnected_with_queue():
    errs = _validate_binding_combination(_ep(binding_kind="UNCONNECTED", is_queued=True))
    assert any("UNCONNECTED" in e and "is_queued" in e for e in errs)


def test_validate_flags_ioc_with_transformer():
    errs = _validate_binding_combination(
        _ep(binding_kind="IOC", transformer_chain=[object()])
    )
    assert any("IOC" in e and "transformer_chain" in e for e in errs)


def test_validate_flags_ldcom_with_signal_group_fields():
    errs = _validate_binding_combination(
        _ep(binding_kind="LDCOM", com_sg_array_access=True)
    )
    assert errs


def test_validate_flags_ldcom_tp_with_transformer():
    errs = _validate_binding_combination(
        _ep(binding_kind="LDCOM", ldcom_api_type="LDCOM_TP", transformer_chain=[object()])
    )
    assert any("LDCOM_TP" in e for e in errs)


def test_validate_flags_com_with_ldcom_field():
    errs = _validate_binding_combination(
        _ep(binding_kind="COM", ldcom_api_type="LDCOM_IF")
    )
    assert errs


def test_validate_flags_inter_swc_with_transformer():
    errs = _validate_binding_combination(
        _ep(binding_kind="INTER_SWC", transformer_chain=[object()])
    )
    assert any("INTER_SWC" in e for e in errs)


def test_validate_flags_triggers_on_com_binding():
    from autosar_configurator.generator.rte.model import EventTriggerTarget

    errs = _validate_binding_combination(
        _ep(binding_kind="COM", trigger_targets=[EventTriggerTarget(task_name="T1")])
    )
    assert any("trigger_targets" in e for e in errs)


def test_validate_accepts_valid_combinations():
    assert _validate_binding_combination(_ep(binding_kind="COM")) == []
    assert _validate_binding_combination(
        _ep(binding_kind="INTER_SWC", shared_var_name="Rte_X", is_composite=True)
    ) == []
    assert _validate_binding_combination(
        _ep(binding_kind="IOC", ioc_channel_name="Rte_Ioc_A")
    ) == []


# ---------------------------------------------------------------------------
# 2. Error priority ordering
# ---------------------------------------------------------------------------

def test_error_priority_ordering():
    assert _get_error_priority("RTE_E_HARD_TRANSFORMER_ERROR") < _get_error_priority(
        "RTE_E_COM_BUSY"
    )
    assert _get_error_priority("RTE_E_COM_BUSY") < _get_error_priority(
        "RTE_E_SOFT_TRANSFORMER_ERROR"
    )
    assert _get_error_priority("RTE_E_SOFT_TRANSFORMER_ERROR") < _get_error_priority(
        "RTE_E_LIMIT"
    )
    assert _get_error_priority("RTE_E_LIMIT") < _get_error_priority("E_OK")


def test_worse_or_equal_error():
    assert _worse_or_equal_error("E_OK", "RTE_E_NO_DATA")
    assert _worse_or_equal_error("RTE_E_NO_DATA", "RTE_E_NO_DATA")
    assert not _worse_or_equal_error("RTE_E_NO_DATA", "E_OK")
    assert _worse_or_equal_error("RTE_E_LIMIT", "RTE_E_HARD_TRANSFORMER_ERROR")


# ---------------------------------------------------------------------------
# 3. UNCONNECTED rendering (composite / array / scalar)
# ---------------------------------------------------------------------------

def _unconnected_service_model() -> RteProjectModel:
    swc = SwcComponentModel(
        instance_name="TestInst",
        swc_type_name="TestSwc",
        is_service=True,
        os_application="App0",
        reads=[
            _ep(
                port_name="RpInfo",
                data_element_name="Info",
                direction="RX",
                binding_kind="UNCONNECTED",
                c_type="MotorInfo_Struct",
                is_composite=True,
                init_value="{0}",
            ),
            _ep(
                port_name="RpBytes",
                data_element_name="Buf",
                direction="RX",
                binding_kind="UNCONNECTED",
                c_type="DiagBytes8_Type",
                is_composite=True,
                is_array=True,
                init_value="{0}",
            ),
            _ep(
                port_name="RpScalar",
                data_element_name="Val",
                direction="RX",
                binding_kind="UNCONNECTED",
                c_type="uint8",
                init_value="7U",
            ),
        ],
    )
    return RteProjectModel(meta=RteMeta(), os_applications=["App0"], swc_components=[swc])


def test_unconnected_composite_uses_compound_literal():
    model = _unconnected_service_model()
    text = render_rte_osapp_c(model, "App0")
    # A bare "{0}" is not a valid C expression; a compound literal is.
    assert "*(data) = (MotorInfo_Struct){0};" in text
    assert "*(data) = {0};" not in text


def test_unconnected_array_zero_fills_buffer():
    model = _unconnected_service_model()
    text = render_rte_osapp_c(model, "App0")
    # Array parameter decays to an element pointer, so the definition must not use P2VAR(typedef)
    assert (
        "FUNC(Std_ReturnType, RTE_CODE) Rte_Read_TestSwc_RpBytes_Buf(DiagBytes8_Type data)"
        in text
    )
    assert "dst[idx] = 0U;" in text


def test_unconnected_scalar_keeps_init_value():
    model = _unconnected_service_model()
    text = render_rte_osapp_c(model, "App0")
    assert "*(data) = 7U;" in text


def test_unconnected_prototype_matches_definition_for_array():
    model = _unconnected_service_model()
    swc = model.swc_components[0]
    header = render_swc_h(swc, model=model)
    body = render_rte_osapp_c(model, "App0")
    proto = "Rte_Read_TestSwc_RpBytes_Buf(DiagBytes8_Type data)"
    assert proto in header
    assert proto in body


# ---------------------------------------------------------------------------
# 4. Multi-target IOC fan-out uses worst-error precedence
# ---------------------------------------------------------------------------

def test_multi_target_ioc_uses_severity_macro():
    swc = SwcComponentModel(
        instance_name="Bridge",
        swc_type_name="BridgeSwc",
        os_application="App0",
        writes=[
            _ep(
                port_name="PpNto1",
                data_element_name="Val",
                direction="TX",
                binding_kind="INTER_SWC",
                shared_var_name="Rte_Bridge_PpNto1_Val",
                c_type="uint8",
                ioc_targets=[("Rte_Ioc_Chan", 0), ("Rte_Ioc_Chan", 1)],
            )
        ],
    )
    model = RteProjectModel(
        meta=RteMeta(), os_applications=["App0"], swc_components=[swc]
    )
    text = render_rte_osapp_c(model, "App0")
    assert "#define RTE_ERR_SEVERITY(err)" in text
    assert "RTE_ERR_SEVERITY(mapped_ret) > RTE_ERR_SEVERITY(ret)" in text


def test_write_triggers_gated_on_ioc_success():
    from autosar_configurator.generator.rte.model import EventTriggerTarget

    swc = SwcComponentModel(
        instance_name="Bridge",
        swc_type_name="BridgeSwc",
        os_application="App0",
        writes=[
            _ep(
                port_name="PpCmd",
                data_element_name="Val",
                direction="TX",
                binding_kind="INTER_SWC",
                shared_var_name="Rte_Bridge_PpCmd_Val",
                c_type="uint8",
                ioc_targets=[("Rte_Ioc_Chan", None)],
                trigger_targets=[EventTriggerTarget(task_name="TaskB", os_event="Ev_Cmd")],
            )
        ],
    )
    model = RteProjectModel(
        meta=RteMeta(), os_applications=["App0"], swc_components=[swc]
    )
    text = render_rte_osapp_c(model, "App0")
    # Trigger only fires when the IOC write succeeded
    assert "if (ret == RTE_E_OK)" in text
    assert "(void)SetEvent(TaskB, Ev_Cmd);" in text


def test_queued_write_triggers_gated_on_ok_without_ioc():
    from autosar_configurator.generator.rte.model import EventTriggerTarget

    swc = SwcComponentModel(
        instance_name="Bridge",
        swc_type_name="BridgeSwc",
        os_application="App0",
        writes=[
            _ep(
                port_name="PpQCmd",
                data_element_name="Val",
                direction="TX",
                binding_kind="INTER_SWC",
                is_queued=True,
                queue_var_name="Rte_Q_Test",
                queue_length=3,
                ioc_targets=[],
                c_type="uint8",
                trigger_targets=[EventTriggerTarget(task_name="TaskB")],
            )
        ],
    )
    model = RteProjectModel(
        meta=RteMeta(), os_applications=["App0"], swc_components=[swc]
    )
    text = render_rte_osapp_c(model, "App0")
    expected_block = (
        "  ResumeAllInterrupts();\n"
        "  if (ret == RTE_E_OK)\n"
        "  {\n"
        "    (void)ActivateTask(TaskB);\n"
        "  }\n"
        "  return ret;"
    )
    assert expected_block in text
