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


def _hoh_hw_filters(hoh: Optional[EcucContainerValue]) -> List[EcucContainerValue]:
    if hoh is None:
        return []
    return [
        s
        for s in (getattr(hoh, "sub_containers", []) or [])
        if _ar_leaf(getattr(s, "definition_ref", None) or "") == "CanHwFilter"
    ]


def _find_existing_hoh_for_handle(
    can_cfg: Any,
    handle: EcucContainerValue,
    direction: str,
) -> Optional[EcucContainerValue]:
    """Resolve an existing ``CanHardwareObject`` via IdSymRef leaf, handle name, or ``_Hoh`` suffix."""
    hohs = _hw_objects(can_cfg)
    if not hohs:
        return None
    by_name = {o.short_name: o for o in hohs}
    sym_ref_name = "CanIfHrhIdSymRef" if direction == "receive" else "CanIfHthIdSymRef"
    sym_leaf = _ref_leaf(handle, sym_ref_name)
    if sym_leaf and sym_leaf in by_name:
        return by_name[sym_leaf]
    if handle.short_name in by_name:
        return by_name[handle.short_name]
    derived = _hoh_name(handle.short_name)
    if derived in by_name:
        return by_name[derived]
    return None


def _next_can_object_id(can_cfg: Any) -> int:
    used = [
        val
        for val in (_param_int(o, "CanObjectId") for o in _hw_objects(can_cfg))
        if val is not None
    ]
    return (max(used) + 1) if used else 0


# Required CanHardwareObject params (LOWER-MULTIPLICITY=1 in the pinned EB
# Can_THA6_AS440 def) that earlier *_Hoh derivations left unset.  Mirrors the list
# written by _create_hardware_object; used to repair old projects that carry HOHs
# from before CanHwFIFOThreshold was written.  Only params with a safe fixed value
# live here — CanIdType / CanObjectId are derived per-handle (extended flag / next id)
# and handled separately in _backfill_hoh_required.
_HOH_REQUIRED_FIXED_DEFAULTS = {"CanHwFIFOThreshold": 1, "CanHwObjectCount": 1}


def _missing_hoh_required(hoh: Optional[EcucContainerValue]) -> List[str]:
    """Return the required CanHardwareObject params absent from ``hoh`` (repair set)."""
    if hoh is None:
        return []
    values = getattr(hoh, "parameter_values", {}) or {}
    missing = [name for name in _HOH_REQUIRED_FIXED_DEFAULTS if name not in values]
    if "CanIdType" not in values:
        missing.append("CanIdType")
    if "CanObjectId" not in values:
        missing.append("CanObjectId")
    return missing


def _backfill_hoh_required(
    svc: CommunicationWorkbenchService,
    can_cfg: Any,
    hoh: EcucContainerValue,
    item: CanMailboxSyncItem,
) -> None:
    """Write the required CanHardwareObject params missing from ``hoh``.

    Only absent params are written, so a user's choices and already-valid HOHs are
    preserved.  ``CanObjectId`` is allocated with ``_next_can_object_id`` rather than
    the definition default 0 so a batch of old HOHs gets unique ids; ``CanIdType``
    follows the handle's extended flag (same derivation as ``_create_hardware_object``).
    """
    for name, default in _HOH_REQUIRED_FIXED_DEFAULTS.items():
        if name not in hoh.parameter_values:
            svc._set_param("Can", hoh, name, default, "ECUC-INTEGER-PARAM-DEF")
    if "CanIdType" not in hoh.parameter_values:
        svc._set_param(
            "Can", hoh, "CanIdType",
            "EXTENDED" if item.is_extended else "STANDARD", "ECUC-ENUMERATION-PARAM-DEF",
        )
    if "CanObjectId" not in hoh.parameter_values:
        svc._set_param("Can", hoh, "CanObjectId", _next_can_object_id(can_cfg), "ECUC-INTEGER-PARAM-DEF")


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
    sym_leaf = _ref_leaf(hrh, "CanIfHrhIdSymRef")
    for rx in _iter_containers_by_def(canif_cfg, "CanIfRxPduCfg"):
        leaf = _ref_leaf(rx, "CanIfRxPduHrhIdRef")
        if leaf and (
            leaf == hrh.short_name
            or leaf == _hoh_name(hrh.short_name)
            or (sym_leaf and leaf == sym_leaf)
        ):
            return rx
    hrh_cid = _param_int(hrh, "CanIfHrhCanId")
    if hrh_cid is not None:
        for rx in _iter_containers_by_def(canif_cfg, "CanIfRxPduCfg"):
            if _param_int(rx, "CanIfRxPduCanId") == hrh_cid:
                return rx
    return None


def _tx_hth_uses_extended(canif_cfg: Any, hth_name: str) -> bool:
    """Best-effort check whether any CanIfTxPduCfg mapped to ``hth_name`` uses extended IDs."""
    if canif_cfg is None or not hth_name:
        return False
    buf_names = {
        b.short_name
        for b in _iter_containers_by_def(canif_cfg, "CanIfBufferCfg")
        if _ref_leaf(b, "CanIfBufferHthRef") == hth_name
    }
    if not buf_names:
        return False
    for tx in _iter_containers_by_def(canif_cfg, "CanIfTxPduCfg"):
        if _ref_leaf(tx, "CanIfTxPduBufferRef") in buf_names:
            cid = _param_int(tx, "CanIfTxPduCanId")
            ctype = _param_str(tx, "CanIfTxPduCanIdType", "").upper()
            if "EXTENDED" in ctype or (cid is not None and cid > 0x7FF):
                return True
    return False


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
        uses_polling = _controller_uses_polling(ctrl, direction)

        # Resolve existing HOH via CanIf*IdSymRef -> handle_name -> <handle>_Hoh.
        existing_hoh = _find_existing_hoh_for_handle(can_cfg, handle, direction)
        hoh_name = existing_hoh.short_name if existing_hoh is not None else _hoh_name(handle_name)

        rx_pdu: Optional[EcucContainerValue] = None
        cid: Optional[int] = None
        cid_type = "STANDARD_CAN"
        hexlbl = ""
        if direction == "receive":
            rx_pdu = _rx_pdu_for_hrh(canif_cfg, handle)
            if rx_pdu is not None:
                cid = _param_int(rx_pdu, "CanIfRxPduCanId")
                cid_type = _param_str(rx_pdu, "CanIfRxPduCanIdType", "STANDARD_CAN")
                hexlbl = _can_id_hex(cid, cid_type)
            is_ext = bool("EXTENDED" in cid_type.upper() or (cid is not None and cid > 0x7FF))
        else:
            is_ext = _tx_hth_uses_extended(canif_cfg, handle_name)

        # 1. Hardware object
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
                    is_extended=is_ext,
                    target_summary=(
                        f"新建 CanHardwareObject {hoh_name} → {ctrl_name}（{object_type}"
                        + ("，轮询" if uses_polling else "，中断") + "）"
                    ),
                    container_path=_container_path("Can", config_set),
                )
            )
        else:
            # Existing HOH: it may lack required params written by an older derivation
            # (e.g. CanHwFIFOThreshold).  Plan an "update" so apply repairs them.
            missing = _missing_hoh_required(existing_hoh)
            if missing:
                action = "update"
                summary = f"补全缺失参数 {', '.join(missing)}（{existing_hoh.short_name}）"
            else:
                action = "unchanged"
                summary = f"已存在 CanHardwareObject {existing_hoh.short_name}"
            plan.items.append(
                CanMailboxSyncItem(
                    action=action,
                    kind="CAN_HARDWARE_OBJECT_RX" if direction == "receive" else "CAN_HARDWARE_OBJECT_TX",
                    controller_name=ctrl_name,
                    handle_name=handle_name,
                    hoh_name=hoh_name,
                    object_type=_param_str(existing_hoh, "CanObjectType", object_type),
                    uses_polling=uses_polling,
                    is_extended=is_ext,
                    target_summary=summary,
                    container_path=_container_path("Can", existing_hoh),
                )
            )

        # 2. Receive filter under the hardware object
        if direction == "receive":
            if rx_pdu is None:
                plan.warnings.append(f"CanIfHrhCfg '{handle_name}' 未匹配到 CanIfRxPduCfg，无法派生滤波器")
            else:
                filter_name = _filter_name(handle_name)
                existing_flt = next(iter(_hoh_hw_filters(existing_hoh)), None)
                if existing_flt is None:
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
                            is_extended=is_ext,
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
                            is_extended=is_ext,
                            target_summary=f"已存在 CanHwFilter {existing_flt.short_name}",
                            container_path=_container_path("Can", existing_flt),
                        )
                    )

        # 3. Polling period ref (only when the controller polls this direction)
        if uses_polling:
            periods = _main_function_periods(can_cfg)
            period_names = {p.short_name for p in periods}
            existing_period_leaf = (
                _ref_leaf(existing_hoh, "CanMainFunctionRWPeriodRef")
                if existing_hoh is not None
                else ""
            )
            has_valid_ref = bool(existing_period_leaf and existing_period_leaf in period_names)
            if existing_hoh is None or not has_valid_ref:
                period = periods[0] if periods else None
                summary = (
                    f"绑定 CanMainFunctionRWPeriodRef → {period.short_name}（{hoh_name}）"
                    if period is not None
                    else f"新建 CanMainFunctionRWPeriods 供 {hoh_name} 轮询引用"
                )
                plan.items.append(
                    CanMailboxSyncItem(
                        action="create",
                        kind="CAN_MAINFUNCTION_PERIOD_REF",
                        controller_name=ctrl_name,
                        handle_name=handle_name,
                        hoh_name=hoh_name,
                        uses_polling=True,
                        target_summary=summary,
                        container_path=_container_path("Can", existing_hoh or config_set),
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
                        target_summary=f"已绑定 CanMainFunctionRWPeriodRef → {existing_period_leaf}",
                        container_path=_container_path("Can", existing_hoh),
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
        if item.action not in ("create", "update"):
            continue
        try:
            if item.kind in ("CAN_HARDWARE_OBJECT_RX", "CAN_HARDWARE_OBJECT_TX"):
                if item.action == "create":
                    _create_hardware_object(svc, can_cfg, config_set, item, result)
                    result.created_hardware_objects += 1
                else:
                    hoh = _find_hoh(can_cfg, item.hoh_name)
                    if hoh is not None:
                        _backfill_hoh_required(svc, can_cfg, hoh, item)
                        result.backfilled_hardware_objects += 1
                    else:
                        result.warnings.append(
                            f"未找到宿主 CanHardwareObject '{item.hoh_name}'，跳过补全缺失参数"
                        )
            elif item.kind == "CAN_HW_FILTER":
                created_flt = _create_hw_filter(svc, can_cfg, config_set, item)
                if created_flt is not None:
                    result.created_hw_filters += 1
                elif _find_hoh(can_cfg, item.hoh_name) is None:
                    result.warnings.append(
                        f"未找到宿主 CanHardwareObject '{item.hoh_name}'，跳过创建 CanHwFilter"
                    )
            elif item.kind == "CAN_MAINFUNCTION_PERIOD_REF":
                created_period, set_ref = _set_polling_ref(svc, can_cfg, config_set, item)
                if created_period:
                    result.created_main_function_periods += 1
                if set_ref:
                    result.set_polling_period_refs += 1
        except PreLockedError as exc:
            result.skipped_locked.append(str(exc))
            continue

    if (
        result.created_hardware_objects
        or result.created_hw_filters
        or result.created_main_function_periods
        or result.set_polling_period_refs
        or result.backfilled_hardware_objects
    ):
        svc._refresh_project_references()
    return result


def _create_hardware_object(
    svc: CommunicationWorkbenchService,
    can_cfg: Any,
    config_set: EcucContainerValue,
    item: CanMailboxSyncItem,
    result: Optional[CanMailboxSyncResult] = None,
) -> EcucContainerValue:
    base = svc._module_base_def("Can")
    svc._check_editable("Can", config_set, None)
    next_obj_id = _next_can_object_id(can_cfg)
    hoh = EcucContainerValue(
        short_name=item.hoh_name,
        definition_ref=f"{base}/CanConfigSet/CanHardwareObject",
        def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
    )
    config_set.add_sub_container(hoh)
    svc._set_param("Can", hoh, "CanObjectType", item.object_type, "ECUC-ENUMERATION-PARAM-DEF")
    svc._set_param("Can", hoh, "CanHandleType", "FULL", "ECUC-ENUMERATION-PARAM-DEF")
    svc._set_param("Can", hoh, "CanIdType", "EXTENDED" if item.is_extended else "STANDARD", "ECUC-ENUMERATION-PARAM-DEF")
    svc._set_param("Can", hoh, "CanHwObjectCount", 1, "ECUC-INTEGER-PARAM-DEF")
    svc._set_param("Can", hoh, "CanHwFIFOThreshold", 1, "ECUC-INTEGER-PARAM-DEF")
    svc._set_param("Can", hoh, "CanObjectId", next_obj_id, "ECUC-INTEGER-PARAM-DEF")
    svc._set_param("Can", hoh, "CanHardwareObjectUsesPolling", bool(item.uses_polling), "ECUC-BOOLEAN-PARAM-DEF")
    if item.controller_name:
        svc._set_ref(
            "Can", hoh, "CanControllerRef",
            svc._ref_prefix("Can", f"CanConfigSet/{item.controller_name}"),
        )

    # Wire back CanIfHrhIdSymRef / CanIfHthIdSymRef when empty or dangling so CanIf<->Can stays consistent.
    canif_cfg = svc._cfg("CanIf")
    if canif_cfg is not None and item.handle_name:
        is_rx = item.object_type == "RECEIVE"
        def_leaf = "CanIfHrhCfg" if is_rx else "CanIfHthCfg"
        sym_ref_name = "CanIfHrhIdSymRef" if is_rx else "CanIfHthIdSymRef"
        handle = next(
            (c for c in _iter_containers_by_def(canif_cfg, def_leaf) if c.short_name == item.handle_name),
            None,
        )
        if handle is not None:
            cur_leaf = _ref_leaf(handle, sym_ref_name)
            known_hoh_names = {o.short_name for o in _hw_objects(can_cfg)}
            if not cur_leaf or cur_leaf not in known_hoh_names:
                try:
                    svc._set_ref(
                        "CanIf",
                        handle,
                        sym_ref_name,
                        svc._container_ref_path("Can", hoh),
                        dest_type="ECUC-SYMBOLIC-NAME-REFERENCE-DEF",
                    )
                except PreLockedError as exc:
                    if result is not None:
                        result.skipped_locked.append(str(exc))
    return hoh


def _create_hw_filter(
    svc: CommunicationWorkbenchService,
    can_cfg: Any,
    config_set: EcucContainerValue,
    item: CanMailboxSyncItem,
) -> Optional[EcucContainerValue]:
    host = _find_hoh(can_cfg, item.hoh_name)
    if host is None:
        return None
    if _hoh_hw_filters(host):
        return None
    base = svc._module_base_def("Can")
    filter_name = _filter_name(item.handle_name)
    if any(f.short_name == filter_name for f in _hw_filters(can_cfg)):
        return None
    svc._check_editable("Can", host, None)
    flt = EcucContainerValue(
        short_name=filter_name,
        definition_ref=f"{base}/CanConfigSet/CanHardwareObject/CanHwFilter",
        def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
    )
    host.add_sub_container(flt)
    if item.can_id is not None:
        svc._set_param("Can", flt, "CanHwFilterCode", int(item.can_id), "ECUC-INTEGER-PARAM-DEF")
        mask = 0x1FFFFFFF if (item.is_extended or item.can_id > 0x7FF) else 0x7FF
        svc._set_param("Can", flt, "CanHwFilterMask", mask, "ECUC-INTEGER-PARAM-DEF")
    else:
        svc._mark_modified("Can")
    return flt


def _find_hoh(can_cfg: Any, hoh_name: str) -> Optional[EcucContainerValue]:
    return next((o for o in _hw_objects(can_cfg) if o.short_name == hoh_name), None)


def _set_polling_ref(
    svc: CommunicationWorkbenchService,
    can_cfg: Any,
    config_set: EcucContainerValue,
    item: CanMailboxSyncItem,
) -> Tuple[bool, bool]:
    """Ensure a ``CanMainFunctionRWPeriods`` container and wire ``CanMainFunctionRWPeriodRef``."""
    if not item.hoh_name:
        return False, False
    created_period = False
    period = _period_container(can_cfg, item.controller_name)
    if period is None:
        period, created_period = _ensure_period_container(svc, can_cfg, config_set)
        if period is None:
            return created_period, False
    host = _find_hoh(can_cfg, item.hoh_name)
    if host is None:
        return created_period, False
    svc._set_ref("Can", host, "CanMainFunctionRWPeriodRef", svc._container_ref_path("Can", period))
    svc._set_param("Can", host, "CanHardwareObjectUsesPolling", True, "ECUC-BOOLEAN-PARAM-DEF")
    return created_period, True


def _ensure_period_container(
    svc: CommunicationWorkbenchService,
    can_cfg: Any,
    config_set: EcucContainerValue,
) -> Tuple[Optional[EcucContainerValue], bool]:
    """Ensure ``CanGeneral/CanMainFunctionRWPeriods`` exists (at module top level) with 1 ms period."""
    base = svc._module_base_def("Can")
    existing = _period_container(can_cfg, "")
    if existing is not None:
        return existing, False
    general = next(iter(_iter_containers_by_def(can_cfg, "CanGeneral")), None)
    if general is None:
        svc._check_editable("Can", can_cfg, None)
        general = EcucContainerValue(
            short_name="CanGeneral",
            definition_ref=f"{base}/CanGeneral",
            def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        can_cfg.add_container(general)
        svc._mark_modified("Can")
    svc._check_editable("Can", general, None)
    rw = EcucContainerValue(
        short_name="CanMainFunctionRWPeriods",
        definition_ref=f"{base}/CanGeneral/CanMainFunctionRWPeriods",
        def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
    )
    general.add_sub_container(rw)
    svc._set_param("Can", rw, "CanMainFunctionPeriod", 0.001, "ECUC-FLOAT-PARAM-DEF")
    return rw, True