"""Previewable derivation of MCAL ``Can`` mailbox / filter / polling configuration.

Companion to the Communication Workbench's channel / message / routing tabs. It
walks the ``CanIf`` receive/transmit handle chain (``CanIfHrhCfg`` for RX,
``CanIfHthCfg`` for TX) down to the referenced ``Can`` controller and plans the
ECUC containers a completed configuration needs:

* a ``CanHardwareObject`` (``CanObjectType`` RECEIVE for each receive handle,
  TRANSMIT for each transmit handle) under ``CanConfigSet`` with
  ``CanControllerRef`` pointing at the referenced controller;
* a nested ``CanHwFilter`` on receive objects with ``CanHwFilterCode`` and
  ``CanHwFilterMask`` covering the referenced ``CanIfRxPduCfg`` CAN ID;
* ``CanMainFunctionRWPeriodRef`` on the hardware object when the controller
  processes that direction in ``POLLING`` mode (``CanRxProcessing`` /
  ``CanTxProcessing``), pointing at a ``CanMainFunctionRWPeriods`` container
  under ``CanGeneral``.

These names are pinned against the EB ``Can_THA6_AS440`` definition used by the
repo's real project (``CanConfigSet`` -> ``CanHardwareObject`` ->
``CanHwFilter``, with ``CanMainFunctionRWPeriods`` under ``CanGeneral``).

Precedent: mirrors ``dbc_sync.plan_dbc_sync`` / ``apply_dbc_sync`` — a pure
``plan_*()`` that never mutates, and an ``apply_*()`` that routes every mutation
through :class:`CommunicationWorkbenchService` so snapshot / undo /
PreLockedError semantics stay identical to the rest of the workbench. Both
endpoints are idempotent: re-running the plan classifies already-derived
objects as ``unchanged``.
"""

import re
from typing import Any, Dict, List, Optional, Tuple

from ..config_manager import PreLockedError
from ..model.configuration_model import EcucContainerValue
from .models import (
    CanMailboxSyncItem,
    CanMailboxSyncPlan,
    CanMailboxSyncResult,
)
from .service import (
    CommunicationWorkbenchService,
    _container_path,
    _param_int,
    _param_str,
    _ref_leaf,
    _iter_containers_by_def,
)


def _sanitize_id(name: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9_]", "_", (name or "").strip())
    return cleaned or "Unnamed"


def _ar_leaf(path: Optional[str]) -> str:
    if not path:
        return ""
    return path.strip().rstrip("/").rsplit("/", 1)[-1]


def _can_id_hex(cid: Optional[int], cid_type: str) -> str:
    if cid is None:
        return ""
    return f"0x{cid:03X}" if "EXTENDED" not in (cid_type or "").upper() else f"0x{cid:08X}"


def _hoh_name(handle_name: str) -> str:
    return f"{_sanitize_id(handle_name)}_Hoh"


def _filter_name(handle_name: str) -> str:
    return f"{_sanitize_id(handle_name)}_Flt"


# ----------------------------------------------------------------------
# Low-level Can module lookups (definition short-names pinned to EB Can_THA6_AS440)
# ----------------------------------------------------------------------

def _can_config_set(can_cfg: Any) -> Optional[EcucContainerValue]:
    if can_cfg is None:
        return None
    return next(iter(_iter_containers_by_def(can_cfg, "CanConfigSet")), None)


def _can_controller_by_leaf(can_cfg: Any, leaf: str) -> Optional[EcucContainerValue]:
    if can_cfg is None or not leaf:
        return None
    for ctrl in _iter_containers_by_def(can_cfg, "CanController"):
        if ctrl.short_name == leaf or _ar_leaf(getattr(ctrl, "definition_ref", None) or "") == leaf:
            return ctrl
    return None


def _canif_ctrl_by_leaf(canif_cfg: Any, leaf: str) -> Optional[EcucContainerValue]:
    """Resolve a ``CanIfCtrlCfg`` (or the leaf of ``CanIfHrh/HthCanCtrlIdRef``) by short-name."""
    if canif_cfg is None or not leaf:
        return None
    for c in _iter_containers_by_def(canif_cfg, "CanIfCtrlCfg"):
        if c.short_name == leaf or _ar_leaf(getattr(c, "definition_ref", None) or "") == leaf:
            return c
    return None


def _resolve_can_controller(project: Any, can_cfg: Any, canif_cfg: Any, canif_leaf: str) -> Optional[EcucContainerValue]:
    """Resolve the ``Can`` controller behind a CanIf handle's ``...CanCtrlIdRef``.

    ``CanIfHrhCanCtrlIdRef`` / ``CanIfHthCanCtrlIdRef`` reference a ``CanIfCtrlCfg``
    container, which references the actual ``Can`` controller via
    ``CanIfCtrlCanCtrlRef``. Walk that chain; when the leaf already names a Can
    controller, match it directly.
    """
    if not canif_leaf:
        return None
    # 1) Try the leaf directly as a Can controller short-name.
    ctrl = _can_controller_by_leaf(can_cfg, canif_leaf)
    if ctrl is not None:
        return ctrl
    # 2) Resolve CanIf Ctrl -> Can controller reference.
    canif_ctrl = _canif_ctrl_by_leaf(canif_cfg, canif_leaf)
    if canif_ctrl is not None:
        target_leaf = _ref_leaf(canif_ctrl, "CanIfCtrlCanCtrlRef")
        if target_leaf:
            ctrl = _can_controller_by_leaf(can_cfg, target_leaf)
            if ctrl is not None:
                return ctrl
    # 3) Fall back to the first configured Can controller.
    return next(iter(_iter_containers_by_def(can_cfg, "CanController")), None)


def _hw_objects(can_cfg: Any) -> List[EcucContainerValue]:
    return list(_iter_containers_by_def(can_cfg, "CanHardwareObject"))


def _hw_filters(can_cfg: Any) -> List[EcucContainerValue]:
    return list(_iter_containers_by_def(can_cfg, "CanHwFilter"))


def _main_function_periods(can_cfg: Any) -> List[EcucContainerValue]:
    return list(_iter_containers_by_def(can_cfg, "CanMainFunctionRWPeriods"))


def _controller_processing(ctrl: Optional[EcucContainerValue], direction: str) -> str:
    """Return the controller's RX/TX processing mode (``POLLING`` default)."""
    if ctrl is None:
        return "POLLING"
    pname = "CanRxProcessing" if direction == "receive" else "CanTxProcessing"
    val = _param_str(ctrl, pname, "").upper()
    if not val:
        # The enum literal list default is POLLING in the EB def; fall back safely.
        return "POLLING"
    return "POLLING" if val in ("POLLING", "MIXED") else val


def _controller_uses_polling(ctrl: Optional[EcucContainerValue], direction: str) -> bool:
    return _controller_processing(ctrl, direction) in ("POLLING", "MIXED")


def _rx_pdu_for_hrh(canif_cfg: Any, hrh: EcucContainerValue) -> Optional[EcucContainerValue]:
    """Find the CanIfRxPduCfg bound to an HRH (via CanIfRxPduHrhIdRef or CAN ID)."""
    if canif_cfg is None:
        return None
    for rx in _iter_containers_by_def(canif_cfg, "CanIfRxPduCfg"):
        leaf = _ref_leaf(rx, "CanIfRxPduHrhIdRef")
        if leaf and (leaf == hrh.short_name or leaf == _hoh_name(hrh.short_name)):
            return rx
    hrh_cid = _param_int(hrh, "CanIfHrhCanId")
    if hrh_cid is not None:
        for rx in _iter_containers_by_def(canif_cfg, "CanIfRxPduCfg"):
            if _param_int(rx, "CanIfRxPduCanId") == hrh_cid:
                return rx
    return None


def _period_container(can_cfg: Any, ctrl_leaf: str) -> Optional[EcucContainerValue]:
    """Return a ``CanMainFunctionRWPeriods`` container targetable for ``ctrl_leaf``."""
    periods = _main_function_periods(can_cfg)
    if not periods:
        return None
    return periods[0]


# ----------------------------------------------------------------------
# Plan (never mutates)
# ----------------------------------------------------------------------

def plan_can_mailbox_sync(project: Any) -> CanMailboxSyncPlan:
    """Preview missing Can mailboxes/filters/polling refs for every loaded CanIf handle.

    Never mutates the project. Missing modules produce an empty plan with
    ``missing_modules`` populated and an explanation in ``warnings``.
    """
    plan = CanMailboxSyncPlan()
    svc = CommunicationWorkbenchService(project)

    canif_cfg = svc._cfg("CanIf")
    can_cfg = svc._cfg("Can")

    missing: List[str] = []
    if canif_cfg is None:
        missing.append("CanIf")
    if can_cfg is None:
        missing.append("Can")
    plan.missing_modules = missing
    if missing:
        plan.warnings.append(
            "未加载 " + "/".join(missing) + "，无法派生 Can 邮箱/滤波器/Polling 周期（跳过）"
        )
        return plan

    config_set = _can_config_set(can_cfg)
    if config_set is None:
        plan.warnings.append("Can 模块缺少 CanConfigSet，跳过邮箱派生")
        return plan
    plan.controller_count = len(list(_iter_containers_by_def(can_cfg, "CanController")))

    # Collect handles: (direction, handle_name, handle_container, controller_leaf)
    handles: List[Tuple[str, str, EcucContainerValue, str]] = []
    for hth in _iter_containers_by_def(canif_cfg, "CanIfHthCfg"):
        leaf = _ref_leaf(hth, "CanIfHthCanCtrlIdRef")
        if not leaf:
            plan.warnings.append(f"CanIfHthCfg '{hth.short_name}' 未引用控制器，跳过")
            continue
        handles.append(("transmit", hth.short_name, hth, leaf))
    for hrh in _iter_containers_by_def(canif_cfg, "CanIfHrhCfg"):
        leaf = _ref_leaf(hrh, "CanIfHrhCanCtrlIdRef")
        if not leaf:
            plan.warnings.append(f"CanIfHrhCfg '{hrh.short_name}' 未引用控制器，跳过")
            continue
        handles.append(("receive", hrh.short_name, hrh, leaf))

    for direction, handle_name, handle, ctrl_leaf in handles:
        ctrl = _resolve_can_controller(project, can_cfg, canif_cfg, ctrl_leaf)
        if ctrl is None:
            plan.warnings.append(f"未在 Can 中找到控制器 '{ctrl_leaf}'，跳过 {handle_name}")
            continue
        ctrl_name = ctrl.short_name
        object_type = "RECEIVE" if direction == "receive" else "TRANSMIT"
        hoh_name = _hoh_name(handle_name)
        uses_polling = _controller_uses_polling(ctrl, direction)

        # 1. Hardware object
        existing_hoh = next((o for o in _hw_objects(can_cfg) if o.short_name == hoh_name), None)
        if existing_hoh is None:
            plan.items.append(
                CanMailboxSyncItem(
                    action="create",
                    kind="CAN_HARDWARE_OBJECT_RX" if direction == "receive" else "CAN_HARDWARE_OBJECT_TX",
                    controller_name=ctrl_name,
                    handle_name=handle_name,
                    hoh_name=hoh_name,
                    object_type=object_type,
                    uses_polling=uses_polling,
                    target_summary=(
                        f"新建 CanHardwareObject {hoh_name} → {ctrl_name}（{object_type}"
                        + ("，轮询" if uses_polling else "，中断") + "）"
                    ),
                    container_path=_container_path("Can", config_set),
                )
            )
        else:
            plan.items.append(
                CanMailboxSyncItem(
                    action="unchanged",
                    kind="CAN_HARDWARE_OBJECT_RX" if direction == "receive" else "CAN_HARDWARE_OBJECT_TX",
                    controller_name=ctrl_name,
                    handle_name=handle_name,
                    hoh_name=existing_hoh.short_name,
                    object_type=_param_str(existing_hoh, "CanObjectType", object_type),
                    uses_polling=uses_polling,
                    target_summary=f"已存在 CanHardwareObject {existing_hoh.short_name}",
                    container_path=_container_path("Can", existing_hoh),
                )
            )

        # 2. Receive filter under the hardware object
        if direction == "receive":
            rx_pdu = _rx_pdu_for_hrh(canif_cfg, handle)
            if rx_pdu is None:
                plan.warnings.append(f"CanIfHrhCfg '{handle_name}' 未匹配到 CanIfRxPduCfg，无法派生滤波器")
            else:
                cid = _param_int(rx_pdu, "CanIfRxPduCanId")
                cid_type = _param_str(rx_pdu, "CanIfRxPduCanIdType", "STANDARD_CAN")
                hexlbl = _can_id_hex(cid, cid_type)
                filter_name = _filter_name(handle_name)
                existing_flt = next((f for f in _hw_filters(can_cfg) if f.short_name == filter_name), None)
                if existing_flt is None:
                    plan.items.append(
                        CanMailboxSyncItem(
                            action="create",
                            kind="CAN_HW_FILTER",
                            controller_name=ctrl_name,
                            handle_name=handle_name,
                            hoh_name=hoh_name,
                            can_id=cid,
                            can_id_hex=hexlbl,
                            target_summary=f"新建 CanHwFilter {filter_name}（覆盖 {hexlbl}）",
                            container_path=_container_path("Can", existing_hoh or handle),
                        )
                    )
                else:
                    plan.items.append(
                        CanMailboxSyncItem(
                            action="unchanged",
                            kind="CAN_HW_FILTER",
                            controller_name=ctrl_name,
                            handle_name=handle_name,
                            hoh_name=hoh_name,
                            can_id=cid,
                            can_id_hex=hexlbl,
                            target_summary=f"已存在 CanHwFilter {existing_flt.short_name}",
                            container_path=_container_path("Can", existing_flt),
                        )
                    )

        # 3. Polling period ref (only when the controller polls this direction)
        if uses_polling:
            period = _period_container(can_cfg, ctrl_leaf)
            if period is None:
                plan.items.append(
                    CanMailboxSyncItem(
                        action="create",
                        kind="CAN_MAINFUNCTION_PERIOD_REF",
                        controller_name=ctrl_name,
                        handle_name=handle_name,
                        hoh_name=hoh_name,
                        uses_polling=True,
                        target_summary=f"新建 CanMainFunctionRWPeriods 供 {hoh_name} 轮询引用",
                        container_path=_container_path("Can", config_set),
                    )
                )
            else:
                plan.items.append(
                    CanMailboxSyncItem(
                        action="unchanged",
                        kind="CAN_MAINFUNCTION_PERIOD_REF",
                        controller_name=ctrl_name,
                        handle_name=handle_name,
                        hoh_name=hoh_name,
                        uses_polling=True,
                        target_summary="已存在 CanMainFunctionRWPeriods 可引用",
                        container_path=_container_path("Can", period),
                    )
                )
    return plan


# ----------------------------------------------------------------------
# Apply (mutates through CommunicationWorkbenchService; PreLockedError-safe)
# ----------------------------------------------------------------------

def apply_can_mailbox_sync(project: Any, plan: CanMailboxSyncPlan) -> CanMailboxSyncResult:
    """Create the Can mailbox/filter/polling-period containers planned as ``create``.

    Routes every mutation through :meth:`CommunicationWorkbenchService._set_param`
    / ``_set_ref`` so PRE-COMPILE locks raise :class:`PreLockedError`, which is
    caught and recorded in ``result.skipped_locked``. Idempotent with respect to
    already-derived objects.
    """
    result = CanMailboxSyncResult()
    svc = CommunicationWorkbenchService(project)
    can_cfg = svc._cfg("Can")
    if can_cfg is None:
        result.warnings.append("Can 模块未加载，跳过派生")
        return result
    config_set = _can_config_set(can_cfg)
    if config_set is None:
        result.warnings.append("Can 模块缺少 CanConfigSet，跳过派生")
        return result

    for item in plan.items:
        if item.action != "create":
            continue
        try:
            if item.kind in ("CAN_HARDWARE_OBJECT_RX", "CAN_HARDWARE_OBJECT_TX"):
                _create_hardware_object(svc, can_cfg, config_set, item)
                result.created_hardware_objects += 1
            elif item.kind == "CAN_HW_FILTER":
                _create_hw_filter(svc, can_cfg, config_set, item)
                result.created_hw_filters += 1
            elif item.kind == "CAN_MAINFUNCTION_PERIOD_REF":
                _set_polling_ref(svc, can_cfg, config_set, item)
                result.set_polling_period_refs += 1
        except PreLockedError as exc:
            result.skipped_locked.append(str(exc))
            continue

    if result.created_hardware_objects or result.created_hw_filters or result.created_main_function_periods:
        svc._refresh_project_references()
    return result


def _create_hardware_object(
    svc: CommunicationWorkbenchService,
    can_cfg: Any,
    config_set: EcucContainerValue,
    item: CanMailboxSyncItem,
) -> EcucContainerValue:
    base = svc._module_base_def("Can")
    svc._check_editable("Can", config_set, None)
    hoh = EcucContainerValue(
        short_name=item.hoh_name,
        definition_ref=f"{base}/CanConfigSet/CanHardwareObject",
        def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
    )
    config_set.add_sub_container(hoh)
    svc._set_param("Can", hoh, "CanObjectType", item.object_type, "ECUC-ENUMERATION-PARAM-DEF")
    svc._set_param("Can", hoh, "CanHandleType", "FULL_CAN", "ECUC-ENUMERATION-PARAM-DEF")
    svc._set_param("Can", hoh, "CanHardwareObjectUsesPolling", bool(item.uses_polling), "ECUC-BOOLEAN-PARAM-DEF")
    if item.controller_name:
        svc._set_ref(
            "Can", hoh, "CanControllerRef",
            svc._ref_prefix("Can", f"CanConfigSet/{item.controller_name}"),
        )
    return hoh


def _create_hw_filter(
    svc: CommunicationWorkbenchService,
    can_cfg: Any,
    config_set: EcucContainerValue,
    item: CanMailboxSyncItem,
) -> Optional[EcucContainerValue]:
    base = svc._module_base_def("Can")
    filter_name = _filter_name(item.handle_name)
    existing = next((f for f in _hw_filters(can_cfg) if f.short_name == filter_name), None)
    if existing is not None:
        return existing
    svc._check_editable("Can", config_set, None)
    flt = EcucContainerValue(
        short_name=filter_name,
        definition_ref=f"{base}/CanConfigSet/CanHardwareObject/CanHwFilter",
        def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
    )
    host = _find_hoh(can_cfg, item.hoh_name)
    if host is not None:
        host.add_sub_container(flt)
    else:
        config_set.add_sub_container(flt)
    if item.can_id is not None:
        svc._set_param("Can", flt, "CanHwFilterCode", int(item.can_id), "ECUC-INTEGER-PARAM-DEF")
        mask = 0x1FFFFFFF if "EXTENDED" in (item.can_id_hex or "") else 0x7FF
        svc._set_param("Can", flt, "CanHwFilterMask", mask, "ECUC-INTEGER-PARAM-DEF")
    return flt


def _find_hoh(can_cfg: Any, hoh_name: str) -> Optional[EcucContainerValue]:
    return next((o for o in _hw_objects(can_cfg) if o.short_name == hoh_name), None)


def _set_polling_ref(
    svc: CommunicationWorkbenchService,
    can_cfg: Any,
    config_set: EcucContainerValue,
    item: CanMailboxSyncItem,
) -> None:
    """Ensure a ``CanMainFunctionRWPeriods`` container and wire ``CanMainFunctionRWPeriodRef``."""
    if not item.hoh_name:
        return
    period = _period_container(can_cfg, item.controller_name)
    if period is None:
        period = _ensure_period_container(svc, can_cfg, config_set)
        if period is None:
            return
    host = _find_hoh(can_cfg, item.hoh_name)
    if host is None:
        return
    svc._set_ref("Can", host, "CanMainFunctionRWPeriodRef", svc._container_ref_path("Can", period))
    svc._set_param("Can", host, "CanHardwareObjectUsesPolling", True, "ECUC-BOOLEAN-PARAM-DEF")


def _ensure_period_container(
    svc: CommunicationWorkbenchService,
    can_cfg: Any,
    config_set: EcucContainerValue,
) -> Optional[EcucContainerValue]:
    """Create ``CanGeneral/CanMainFunctionRWPeriods`` with a ``CanMainFunctionPeriod`` FLOAT."""
    base = svc._module_base_def("Can")
    existing = _period_container(can_cfg, "")
    if existing is not None:
        return existing
    svc._check_editable("Can", config_set, None)
    general = next(iter(_iter_containers_by_def(can_cfg, "CanGeneral")), None)
    if general is None:
        general = EcucContainerValue(
            short_name="CanGeneral",
            definition_ref=f"{base}/CanGeneral",
            def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        config_set.add_sub_container(general)
        svc._mark_modified("Can")
    rw = EcucContainerValue(
        short_name="CanMainFunctionRWPeriods",
        definition_ref=f"{base}/CanGeneral/CanMainFunctionRWPeriods",
        def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
    )
    general.add_sub_container(rw)
    svc._set_param("Can", rw, "CanMainFunctionPeriod", 10.0, "ECUC-FLOAT-PARAM-DEF")
    return rw