"""EthSM (Ethernet State Manager) CRUD, validation, and diagnostics.

Coordinates ComM ↔ EthIf for Ethernet networks: startup/shutdown state machine,
transceiver control, and two-stage (TcpIp) vs one-stage (Avb) communication requests.
"""

from typing import TYPE_CHECKING, List, Optional, Tuple

from ..config_manager import PreLockedError
from ..model.configuration_model import EcucContainerValue
from .models import CommDiagnostic, EthSMGeneralInfo, EthSMNetworkRow

if TYPE_CHECKING:
    from .service import CommunicationWorkbenchService

ETHSM_STACK_TYPES: Tuple[str, ...] = ("TcpIp", "Avb")

ETHSM_MAIN_FUNCTION_PERIOD_MIN_MS = 5.0
ETHSM_MAIN_FUNCTION_PERIOD_MAX_MS = 1000.0
ETHSM_MAX_NUM_RETRY_LIMIT = 10


def _ar_leaf(path: Optional[str]) -> str:
    if not path:
        return ""
    return path.strip().rstrip("/").rsplit("/", 1)[-1]


def _param_raw(container: Optional[EcucContainerValue], name: str):
    if container is None:
        return None
    if not hasattr(container, "parameter_values"):
        return None
    pv = container.parameter_values.get(name)
    return pv.value if pv is not None else None


def _param_bool(container: Optional[EcucContainerValue], name: str, default: bool = False) -> bool:
    raw = _param_raw(container, name)
    if raw is None:
        return default
    if isinstance(raw, bool):
        return raw
    text = str(raw).strip().lower()
    if text in ("true", "1", "yes"):
        return True
    if text in ("false", "0", "no"):
        return False
    return default


def _parse_float(raw) -> Optional[float]:
    if raw is None or isinstance(raw, bool):
        return None
    text = str(raw).strip()
    if not text:
        return None
    try:
        return float(text)
    except ValueError:
        return None


def _parse_int(raw) -> Optional[int]:
    if raw is None or isinstance(raw, bool):
        return None
    text = str(raw).strip()
    if not text:
        return None
    try:
        return int(text, 0)
    except ValueError:
        try:
            return int(float(text))
        except ValueError:
            return None


def _sec_to_ms(sec: Optional[float]) -> Optional[float]:
    if sec is None:
        return None
    return round(float(sec) * 1000.0, 3)


def _ms_to_sec(ms, field_label: str) -> float:
    if isinstance(ms, bool):
        raise ValueError(f"无效的 {field_label}: {ms!r}")
    try:
        val = float(ms)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"无效的 {field_label}: {ms!r}") from exc
    if val < 0:
        raise ValueError(f"{field_label} 不能为负数: {val}")
    return round(val / 1000.0, 6)


# ======================================================================
# EthSM General
# ======================================================================


def _find_ethsm_general(svc: "CommunicationWorkbenchService") -> Optional[EcucContainerValue]:
    from .service import _iter_containers_by_def

    ethsm_cfg = svc._cfg("EthSM")
    if ethsm_cfg is None:
        return None
    return next(iter(_iter_containers_by_def(ethsm_cfg, "EthSMGeneral")), None)


def get_ethsm_general(svc: "CommunicationWorkbenchService") -> Optional[EthSMGeneralInfo]:
    """Return global parameters from ``EthSM/EthSMGeneral`` or ``None`` if EthSM is absent."""
    from .service import _container_path

    if svc._cfg("EthSM") is None:
        return None
    gen = _find_ethsm_general(svc)
    if gen is None:
        return EthSMGeneralInfo(loaded=True, container_path="/EthSM")
    return EthSMGeneralInfo(
        main_function_period_ms=_sec_to_ms(_parse_float(_param_raw(gen, "EthSMMainFunctionPeriod"))),
        dev_error_detect=_param_bool(gen, "EthSMDevErrorDetect", True),
        loaded=True,
        container_path=_container_path("EthSM", gen),
    )


def update_ethsm_general(
    svc: "CommunicationWorkbenchService",
    *,
    main_function_period_ms: Optional[float] = None,
    dev_error_detect: Optional[bool] = None,
    enable_ethif_api_timeout: Optional[bool] = None,
) -> EcucContainerValue:
    """Update parameters on ``EthSM/EthSMGeneral``."""
    ethsm_cfg = svc._cfg("EthSM")
    if ethsm_cfg is None:
        raise ValueError("当前工程未加载 EthSM 模块")

    gen = _find_ethsm_general(svc)
    if gen is None:
        svc._check_editable("EthSM", ethsm_cfg, None)
        gen = EcucContainerValue(
            short_name="EthSMGeneral",
            definition_ref=f"{svc._module_base_def('EthSM')}/EthSMGeneral",
            def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        ethsm_cfg.add_container(gen)
        svc._mark_modified("EthSM")

    if main_function_period_ms is not None:
        if not (ETHSM_MAIN_FUNCTION_PERIOD_MIN_MS <= float(main_function_period_ms) <= ETHSM_MAIN_FUNCTION_PERIOD_MAX_MS):
            raise ValueError(
                f"EthSMMainFunctionPeriod 超出有效范围 "
                f"({ETHSM_MAIN_FUNCTION_PERIOD_MIN_MS}..{ETHSM_MAIN_FUNCTION_PERIOD_MAX_MS} ms): {main_function_period_ms}"
            )
        svc._set_param("EthSM", gen, "EthSMMainFunctionPeriod", _ms_to_sec(main_function_period_ms, "EthSMMainFunctionPeriod"), "ECUC-FLOAT-PARAM-DEF")
    if dev_error_detect is not None:
        svc._set_param("EthSM", gen, "EthSMDevErrorDetect", bool(dev_error_detect), "ECUC-BOOLEAN-PARAM-DEF")
    if enable_ethif_api_timeout is not None:
        svc._set_param("EthSM", gen, "EthSMEnableEthIfApiTimeout", bool(enable_ethif_api_timeout), "ECUC-BOOLEAN-PARAM-DEF")

    return gen


# ======================================================================
# EthSM Network CRUD
# ======================================================================


def list_ethsm_network_rows(svc: "CommunicationWorkbenchService") -> List[EthSMNetworkRow]:
    """List all ``EthSMNetwork`` entries with refs, stack type, and retry parameters."""
    from .service import _container_path, _iter_containers_by_def, _param_str, _ref_raw

    ethsm_cfg = svc._cfg("EthSM")
    if ethsm_cfg is None:
        return []

    rows: List[EthSMNetworkRow] = []
    for net in _iter_containers_by_def(ethsm_cfg, "EthSMNetwork"):
        net_path = _container_path("EthSM", net)
        comm_ref = _ref_raw(net, "EthSMComMNetworkHandleRef")
        comm_name = _ar_leaf(comm_ref)
        ethif_ref = _ref_raw(net, "EthSMEthIfControllerRef")
        ethif_name = _ar_leaf(ethif_ref)

        # Reference integrity
        broken = False
        comm_rv = net.reference_values.get("EthSMComMNetworkHandleRef")
        if svc._cfg("ComM") is not None and (
            comm_rv is None or not (comm_rv.value_ref or "").strip() or not svc._resolve_target_exists(comm_rv, "ComM")
        ):
            broken = True
        ethif_rv = net.reference_values.get("EthSMEthIfControllerRef")
        if svc._cfg("EthIf") is not None and (
            ethif_rv is None or not (ethif_rv.value_ref or "").strip() or not svc._resolve_target_exists(ethif_rv, "EthIf")
        ):
            broken = True

        stack_type = _param_str(net, "EthSMStackType", "TcpIp")
        timeout_sec = _parse_float(_param_raw(net, "EthSMConfirmationTimeout"))

        rows.append(
            EthSMNetworkRow(
                network_name=net.short_name,
                network_id=None,
                stack_type=stack_type,
                has_broken_link=broken,
                confirmation_timeout_ms=_sec_to_ms(timeout_sec),
                max_num_retry=_parse_int(_param_raw(net, "EthSMMaxNumRetry")),
                container_path=net_path,
            )
        )
    return rows


def add_ethsm_network(
    svc: "CommunicationWorkbenchService",
    *,
    network_name: str,
    comm_channel_ref: str = "",
    ethif_ctrl_ref: str = "",
    stack_type: str = "TcpIp",
    confirmation_timeout_ms: float = 100.0,
    max_num_retry: int = 0,
) -> EcucContainerValue:
    """Create an ``EthSMNetwork`` container."""
    from .service import _iter_containers_by_def

    network_name = (network_name or "").strip()
    if not network_name:
        raise ValueError("EthSM 网络名不能为空")
    if stack_type not in ETHSM_STACK_TYPES:
        raise ValueError(f"不支持的 EthSMStackType: {stack_type!r}")
    if isinstance(max_num_retry, bool) or not (0 <= int(max_num_retry) <= ETHSM_MAX_NUM_RETRY_LIMIT):
        raise ValueError(f"EthSMMaxNumRetry 超出范围 (0..{ETHSM_MAX_NUM_RETRY_LIMIT}): {max_num_retry!r}")
    if float(confirmation_timeout_ms) <= 0:
        raise ValueError(f"EthSMConfirmationTimeout 必须大于 0: {confirmation_timeout_ms}")

    ethsm_cfg = svc._cfg("EthSM")
    if ethsm_cfg is None:
        raise ValueError("当前工程未加载 EthSM 模块")
    if any(c.short_name == network_name for c in _iter_containers_by_def(ethsm_cfg, "EthSMNetwork")):
        raise ValueError(f"EthSMNetwork '{network_name}' 已存在")

    svc._check_editable("EthSM", ethsm_cfg, None)
    base = svc._module_base_def("EthSM")
    net_c = EcucContainerValue(
        short_name=network_name,
        definition_ref=f"{base}/EthSMNetwork",
        def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
    )
    ethsm_cfg.add_container(net_c)

    try:
        svc._set_param("EthSM", net_c, "EthSMStackType", stack_type, "ECUC-ENUMERATION-PARAM-DEF")
        svc._set_param(
            "EthSM", net_c, "EthSMConfirmationTimeout",
            _ms_to_sec(confirmation_timeout_ms, "EthSMConfirmationTimeout"),
            "ECUC-FLOAT-PARAM-DEF",
        )
        svc._set_param("EthSM", net_c, "EthSMMaxNumRetry", int(max_num_retry), "ECUC-INTEGER-PARAM-DEF")

        if comm_channel_ref.strip():
            svc._set_ref(
                "EthSM", net_c, "EthSMComMNetworkHandleRef", comm_channel_ref.strip(),
                dest_type="ECUC-SYMBOLIC-NAME-REFERENCE-DEF",
            )
        if ethif_ctrl_ref.strip():
            svc._set_ref(
                "EthSM", net_c, "EthSMEthIfControllerRef", ethif_ctrl_ref.strip(),
                dest_type="ECUC-SYMBOLIC-NAME-REFERENCE-DEF",
            )
    except PreLockedError:
        ethsm_cfg.remove_container(net_c)
        raise

    svc._refresh_project_references()
    return net_c


def update_ethsm_network(
    svc: "CommunicationWorkbenchService",
    network_name: str,
    *,
    comm_channel_ref: Optional[str] = None,
    ethif_ctrl_ref: Optional[str] = None,
    stack_type: Optional[str] = None,
    confirmation_timeout_ms: Optional[float] = None,
    max_num_retry: Optional[int] = None,
) -> EcucContainerValue:
    """Update fields on an existing ``EthSMNetwork``."""
    from .service import _iter_containers_by_def

    ethsm_cfg = svc._cfg("EthSM")
    if ethsm_cfg is None:
        raise ValueError("当前工程未加载 EthSM 模块")
    net_c = next(
        (c for c in _iter_containers_by_def(ethsm_cfg, "EthSMNetwork") if c.short_name == network_name),
        None,
    )
    if net_c is None:
        raise ValueError(f"未找到 EthSMNetwork '{network_name}'")

    if stack_type is not None:
        if stack_type not in ETHSM_STACK_TYPES:
            raise ValueError(f"不支持的 EthSMStackType: {stack_type!r}")
        svc._set_param("EthSM", net_c, "EthSMStackType", stack_type, "ECUC-ENUMERATION-PARAM-DEF")
    if confirmation_timeout_ms is not None:
        if float(confirmation_timeout_ms) <= 0:
            raise ValueError(f"EthSMConfirmationTimeout 必须大于 0: {confirmation_timeout_ms}")
        svc._set_param(
            "EthSM", net_c, "EthSMConfirmationTimeout",
            _ms_to_sec(confirmation_timeout_ms, "EthSMConfirmationTimeout"),
            "ECUC-FLOAT-PARAM-DEF",
        )
    if max_num_retry is not None:
        if isinstance(max_num_retry, bool) or not (0 <= int(max_num_retry) <= ETHSM_MAX_NUM_RETRY_LIMIT):
            raise ValueError(f"EthSMMaxNumRetry 超出范围 (0..{ETHSM_MAX_NUM_RETRY_LIMIT}): {max_num_retry!r}")
        svc._set_param("EthSM", net_c, "EthSMMaxNumRetry", int(max_num_retry), "ECUC-INTEGER-PARAM-DEF")

    if comm_channel_ref is not None:
        if comm_channel_ref.strip():
            svc._set_ref(
                "EthSM", net_c, "EthSMComMNetworkHandleRef", comm_channel_ref.strip(),
                dest_type="ECUC-SYMBOLIC-NAME-REFERENCE-DEF",
            )
        else:
            svc._check_editable("EthSM", net_c, "EthSMComMNetworkHandleRef")
            net_c.reference_values.pop("EthSMComMNetworkHandleRef", None)
            svc._mark_modified("EthSM")

    if ethif_ctrl_ref is not None:
        if ethif_ctrl_ref.strip():
            svc._set_ref(
                "EthSM", net_c, "EthSMEthIfControllerRef", ethif_ctrl_ref.strip(),
                dest_type="ECUC-SYMBOLIC-NAME-REFERENCE-DEF",
            )
        else:
            svc._check_editable("EthSM", net_c, "EthSMEthIfControllerRef")
            net_c.reference_values.pop("EthSMEthIfControllerRef", None)
            svc._mark_modified("EthSM")

    svc._refresh_project_references()
    return net_c


def delete_ethsm_network(svc: "CommunicationWorkbenchService", network_name: str) -> bool:
    """Remove an ``EthSMNetwork`` container."""
    from .service import _iter_containers_by_def

    ethsm_cfg = svc._cfg("EthSM")
    if ethsm_cfg is None:
        return False
    net_c = next(
        (c for c in _iter_containers_by_def(ethsm_cfg, "EthSMNetwork") if c.short_name == network_name),
        None,
    )
    if net_c is None:
        return False
    svc._check_editable("EthSM", net_c, None)
    if getattr(net_c, "parent", None) is not None:
        net_c.parent.remove_sub_container(net_c)
    else:
        ethsm_cfg.remove_container(net_c)
    if hasattr(svc.project, "unregister_container_references"):
        svc.project.unregister_container_references(net_c)
    svc._mark_modified("EthSM")
    svc._refresh_project_references()
    return True


# ======================================================================
# EthSM Diagnostics
# ======================================================================


def collect_ethsm_diagnostics(svc: "CommunicationWorkbenchService") -> List[CommDiagnostic]:
    """Validate EthSMNetwork refs, stack type, and retry/timeout parameters."""
    from .service import _container_path, _iter_containers_by_def, _param_str

    ethsm_cfg = svc._cfg("EthSM")
    if ethsm_cfg is None:
        return []

    diags: List[CommDiagnostic] = []

    # Global general checks
    gen = _find_ethsm_general(svc)
    period_sec = _parse_float(_param_raw(gen, "EthSMMainFunctionPeriod")) if gen is not None else None
    if gen is not None and period_sec is not None and (
        period_sec < ETHSM_MAIN_FUNCTION_PERIOD_MIN_MS / 1000.0
        or period_sec > ETHSM_MAIN_FUNCTION_PERIOD_MAX_MS / 1000.0
    ):
        diags.append(
            CommDiagnostic(
                severity="warning",
                code="ETHSM_MAIN_PERIOD_INVALID",
                message=(
                    f"EthSMMainFunctionPeriod={_sec_to_ms(period_sec)} ms 超出有效范围 "
                    f"({ETHSM_MAIN_FUNCTION_PERIOD_MIN_MS}..{ETHSM_MAIN_FUNCTION_PERIOD_MAX_MS} ms)"
                ),
                module_name="EthSM",
                container_path=_container_path("EthSM", gen),
                parameter_name="EthSMMainFunctionPeriod",
                workbench_tab=9,
                suggested_fix="将 EthSMMainFunctionPeriod 调整到 5..1000 ms 范围内",
                auto_fixable=True,
            )
        )

    for net in _iter_containers_by_def(ethsm_cfg, "EthSMNetwork"):
        net_path = _container_path("EthSM", net)

        # 1. Stack type validity
        stack_type = _param_str(net, "EthSMStackType", "TcpIp")
        if stack_type not in ETHSM_STACK_TYPES:
            diags.append(
                CommDiagnostic(
                    severity="error",
                    code="ETHSM_STACK_TYPE_INVALID",
                    message=f"EthSMNetwork '{net.short_name}' 的 EthSMStackType={stack_type!r} 无效（应为 TcpIp 或 Avb）",
                    module_name="EthSM",
                    container_path=net_path,
                    parameter_name="EthSMStackType",
                    workbench_tab=9,
                    suggested_fix="将 EthSMStackType 设为 TcpIp 或 Avb",
                    auto_fixable=True,
                )
            )

        # 2. ComM channel reference
        comm_rv = net.reference_values.get("EthSMComMNetworkHandleRef")
        if comm_rv is None or not (comm_rv.value_ref or "").strip() or not svc._resolve_target_exists(comm_rv, "ComM"):
            diags.append(
                CommDiagnostic(
                    severity="error",
                    code="ETHSM_BROKEN_REF",
                    message=f"EthSMNetwork '{net.short_name}' 缺少或失效 ComM 通道引用 EthSMComMNetworkHandleRef",
                    module_name="EthSM",
                    container_path=net_path,
                    parameter_name="EthSMComMNetworkHandleRef",
                    workbench_tab=9,
                    suggested_fix="绑定有效的 ComMChannel",
                )
            )

        # 3. EthIf controller reference
        ethif_rv = net.reference_values.get("EthSMEthIfControllerRef")
        if ethif_rv is None or not (ethif_rv.value_ref or "").strip() or not svc._resolve_target_exists(ethif_rv, "EthIf"):
            diags.append(
                CommDiagnostic(
                    severity="error",
                    code="ETHSM_BROKEN_REF",
                    message=f"EthSMNetwork '{net.short_name}' 缺少或失效 EthIf 控制器引用 EthSMEthIfControllerRef",
                    module_name="EthSM",
                    container_path=net_path,
                    parameter_name="EthSMEthIfControllerRef",
                    workbench_tab=9,
                    suggested_fix="绑定有效的 EthIfController",
                )
            )

        # 4. MaxNumRetry range
        retry = _parse_int(_param_raw(net, "EthSMMaxNumRetry"))
        if retry is not None and not (0 <= retry <= ETHSM_MAX_NUM_RETRY_LIMIT):
            diags.append(
                CommDiagnostic(
                    severity="warning",
                    code="ETHSM_RETRY_OUT_OF_RANGE",
                    message=f"EthSMNetwork '{net.short_name}' 的 EthSMMaxNumRetry={retry} 超出范围 (0..{ETHSM_MAX_NUM_RETRY_LIMIT})",
                    module_name="EthSM",
                    container_path=net_path,
                    parameter_name="EthSMMaxNumRetry",
                    workbench_tab=9,
                    suggested_fix="调整 EthSMMaxNumRetry 到 0..10",
                    auto_fixable=True,
                )
            )

        # 5. ComMNmVariant alignment: ETH channel with UdpNm should not be NONE
        comm_leaf = _ar_leaf(comm_rv.value_ref) if comm_rv is not None and comm_rv.value_ref else ""
        if comm_leaf and svc._cfg("UdpNm") is not None and svc._cfg("ComM") is not None:
            from .service import _iter_containers_by_def, _param_str as _ps

            comm_cfg = svc._cfg("ComM")
            for ch in _iter_containers_by_def(comm_cfg, "ComMChannel"):
                if ch.short_name != comm_leaf:
                    continue
                for sub in getattr(ch, "sub_containers", []) or []:
                    if _ar_leaf(getattr(sub, "definition_ref", None)) == "ComMNetworkManagement":
                        variant = _ps(sub, "ComMNmVariant", "").upper()
                        if variant == "NONE":
                            diags.append(
                                CommDiagnostic(
                                    severity="warning",
                                    code="ETHSM_COMM_VARIANT_MISMATCH",
                                    message=(
                                        f"EthSMNetwork '{net.short_name}' 关联的 ComMChannel '{comm_leaf}' "
                                        f"ComMNmVariant=NONE，但 UdpNm 已加载（应设为 FULL/PASSIVE）"
                                    ),
                                    module_name="ComM",
                                    container_path=net_path,
                                    parameter_name="ComMNmVariant",
                                    workbench_tab=9,
                                    suggested_fix=f"将 {comm_leaf} 的 ComMNmVariant 设为 FULL 或 PASSIVE",
                                    auto_fixable=True,
                                )
                            )
                        break
                break

    return diags
