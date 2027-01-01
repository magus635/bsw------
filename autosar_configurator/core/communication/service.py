"""Pure-Python domain service aggregating and editing the AUTOSAR communication stack."""

import copy
from typing import Any, Dict, Iterable, List, Optional, Sequence, Set, Tuple

from ..config_manager import PreLockedError
from ..model.configuration_model import EcucContainerValue, EcucModuleConfiguration, EcucReferenceValue
from ..model.ecuc_paths import strip_ecuc_prefixes
from ...generator.rte.workbench_service import snapshot_rte_config, restore_rte_config
from .bit_layout import analyze_pdu_bit_layout
from .models import (
    CanNmChannelRow,
    CanNmGlobalConfigInfo,
    ComGwMappingRow,
    CommChannelRow,
    CommDiagnostic,
    CommMessageRow,
    CommSolvingPlan,
    CommSolvingResult,
    CommUpdatePlan,
    CommUpdateResult,
    ComSignalGroupPlan,
    ComSignalGroupResult,
    ComSignalGroupRow,
    CommSignalRow,
    ComIPduGroupRow,
    CanNmPncInfo,
    ComMPncRow,
    IpduMGlobalConfigInfo,
    IpduMPathwayRow,
    PduRRoutingRow,
    SecOCGlobalConfigInfo,
    SecOCPduRow,
)

COMM_MODULES: Tuple[str, ...] = (
    "Can",
    "CanTrcv",
    "CanIf",
    "CanSM",
    "CanNm",
    "CanTp",
    "IpduM",
    "SecOC",
    "PduR",
    "Com",
    "ComM",
    "EcuC",
    "Nm",
    "UdpNm",
    "EthIf",
    "EthSM",
)

ANCHOR_PRIORITY: Tuple[str, ...] = ("Com", "PduR", "CanIf", "CanSM", "ComM", "Can", "CanNm", "IpduM", "SecOC")

CAN_ID_TYPES: Tuple[str, ...] = (
    "STANDARD_CAN",
    "EXTENDED_CAN",
    "STANDARD_FD_CAN",
    "EXTENDED_FD_CAN",
)

COM_TX_MODES: Tuple[str, ...] = ("PERIODIC", "DIRECT", "MIXED", "NONE")

COM_SIGNAL_TYPES: Tuple[str, ...] = (
    "BOOLEAN",
    "UINT8",
    "UINT16",
    "UINT32",
    "UINT64",
    "SINT8",
    "SINT16",
    "SINT32",
    "SINT64",
    "FLOAT32",
    "FLOAT64",
    "UINT8_N",
)

COM_ENDIANNESS: Tuple[str, ...] = ("BIG_ENDIAN", "LITTLE_ENDIAN", "OPAQUE")

COM_TRANSFER_PROPS: Tuple[str, ...] = (
    "PENDING",
    "TRIGGERED",
    "TRIGGERED_ON_CHANGE",
    "TRIGGERED_ON_CHANGE_WITHOUT_REPETITION",
    "TRIGGERED_WITHOUT_REPETITION",
)


def _ar_leaf(path: Optional[str]) -> str:
    if not path:
        return ""
    return path.strip().rstrip("/").rsplit("/", 1)[-1]


def _parse_int(raw: Any) -> Optional[int]:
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


def _parse_float(raw: Any) -> Optional[float]:
    if raw is None or isinstance(raw, bool):
        return None
    text = str(raw).strip()
    if not text:
        return None
    try:
        return float(text)
    except ValueError:
        return None


def _iter_containers_by_def(cfg: Any, def_leaf: str) -> Iterable[EcucContainerValue]:
    if cfg is None:
        return []
    found: List[EcucContainerValue] = []

    def _walk(c: EcucContainerValue) -> None:
        if _ar_leaf(getattr(c, "definition_ref", None)) == def_leaf:
            found.append(c)
        for sub in getattr(c, "sub_containers", []) or []:
            _walk(sub)

    for top in getattr(cfg, "containers", []) or []:
        _walk(top)
    return found


def _get_all_refs(container: EcucContainerValue, ref_name: str) -> List[EcucReferenceValue]:
    refs: List[EcucReferenceValue] = []
    single = getattr(container, "reference_values", {}).get(ref_name)
    if single is not None:
        refs.append(single)
    multi = getattr(container, "multi_reference_values", {}).get(ref_name, []) or []
    refs.extend(multi)
    return refs


def _ref_leaf(container: Optional[EcucContainerValue], ref_name: str) -> str:
    if container is None:
        return ""
    refs = _get_all_refs(container, ref_name)
    for r in refs:
        if r.value_ref:
            return _ar_leaf(r.value_ref)
    return ""


def _ref_raw(container: Optional[EcucContainerValue], ref_name: str) -> str:
    if container is None:
        return ""
    refs = _get_all_refs(container, ref_name)
    for r in refs:
        if r.value_ref and r.value_ref.strip():
            return r.value_ref.strip().rstrip("/")
    return ""


def _param_str(container: Optional[EcucContainerValue], param_name: str, default: str = "") -> str:
    if container is None:
        return default
    pv = container.parameter_values.get(param_name)
    if pv is None or pv.value is None:
        return default
    text = str(pv.value).strip()
    return text if text else default


def _param_int(container: Optional[EcucContainerValue], param_name: str) -> Optional[int]:
    if container is None:
        return None
    pv = container.parameter_values.get(param_name)
    return _parse_int(pv.value) if pv is not None else None


def _param_float(container: Optional[EcucContainerValue], param_name: str) -> Optional[float]:
    if container is None:
        return None
    pv = container.parameter_values.get(param_name)
    return _parse_float(pv.value) if pv is not None else None


def _container_path(module_name: str, container: EcucContainerValue) -> str:
    try:
        p = container.get_path()
        if p:
            stripped = strip_ecuc_prefixes(p)
            if stripped.startswith(f"/{module_name}/"):
                return stripped
            return f"/{module_name}{stripped}" if stripped.startswith("/") else f"/{module_name}/{stripped}"
    except Exception:
        pass
    return f"/{module_name}/{container.short_name}"


class CommunicationWorkbenchService:
    """Qt-free domain coordinator for the Communication Workbench (channels, messages, signals, routing, group/E2E, mailbox)."""

    def __init__(self, project: Any) -> None:
        self.project = project

    # ------------------------------------------------------------------
    # Module lookups, snapshots & low-level mutation helpers
    # ------------------------------------------------------------------

    def _managers(self) -> Dict[str, Any]:
        return getattr(self.project, "module_managers", {}) or {}

    def _mgr(self, module_name: str) -> Optional[Any]:
        mgr = self._managers().get(module_name)
        if mgr is not None and getattr(mgr, "configuration", None) is not None:
            return mgr
        return None

    def _cfg(self, module_name: str) -> Optional[Any]:
        mgr = self._mgr(module_name)
        return getattr(mgr, "configuration", None) if mgr is not None else None

    def is_module_loaded(self, module_name: str) -> bool:
        return self._cfg(module_name) is not None

    def loaded_comm_modules(self) -> List[str]:
        return [m for m in COMM_MODULES if self._cfg(m) is not None]

    def has_comm_modules(self) -> bool:
        return any(self._cfg(m) is not None for m in COMM_MODULES if m != "EcuC")

    @staticmethod
    def anchor_module_for_project(project: Any) -> Optional[str]:
        managers = getattr(project, "module_managers", {}) or {}
        for mod in ANCHOR_PRIORITY:
            mgr = managers.get(mod)
            if mgr is not None and getattr(mgr, "configuration", None) is not None:
                return mod
        return None

    def _module_base_def(self, module_name: str) -> str:
        mgr = self._mgr(module_name)
        if mgr is not None:
            mdef = getattr(mgr, "module_def", None)
            cfg = getattr(mgr, "configuration", None)
            raw = (
                getattr(mdef, "ar_path", None)
                or getattr(mdef, "definition_ref", None)
                or getattr(cfg, "definition_ref", None)
            )
            if raw:
                return str(raw).rstrip("/")
        return f"/AUTOSAR/EcucDefs/{module_name}"

    def _ref_prefix(self, module_name: str, sub_path: Optional[str] = None) -> str:
        proj_type = getattr(self.project, "project_type", None)
        type_name = getattr(proj_type, "name", "")
        if type_name == "EB_TRESOS":
            return f"/{module_name}/{sub_path}" if sub_path else f"/{module_name}/{module_name}"
        return f"/ActiveEcuC/{module_name}/{sub_path}" if sub_path else f"/ActiveEcuC/{module_name}"

    def _container_ref_path(self, module_name: str, container: EcucContainerValue) -> str:
        sub_path = _container_path(module_name, container).lstrip("/")
        if sub_path.startswith(f"{module_name}/"):
            sub_path = sub_path[len(module_name) + 1:]
        proj_type = getattr(self.project, "project_type", None)
        type_name = getattr(proj_type, "name", "")
        if type_name == "EB_TRESOS":
            cfg_sn = getattr(self._cfg(module_name), "short_name", None) or module_name
            return f"/{module_name}/{cfg_sn}/{sub_path}"
        return f"/ActiveEcuC/{module_name}/{sub_path}"

    def _check_editable(self, module_name: str, instance: Any, prop: Optional[str] = None) -> None:
        mgr = self._mgr(module_name)
        checker = getattr(mgr, "check_editable", None) if mgr is not None else None
        if callable(checker):
            checker(instance, prop)

    def _mark_modified(self, module_name: str) -> None:
        cfg = self._cfg(module_name)
        if cfg is not None:
            cfg.is_modified = True
        if self.project is not None and hasattr(self.project, "is_modified"):
            self.project.is_modified = True

    def _set_param(
        self,
        module_name: str,
        container: EcucContainerValue,
        name: str,
        value: Any,
        dest_type: str,
        *,
        def_path: Optional[str] = None,
    ) -> None:
        self._check_editable(module_name, container, name)
        dref = def_path or f"{(container.definition_ref or self._module_base_def(module_name)).rstrip('/')}/{name}"
        container.set_parameter_value(name, value, dref)
        container.parameter_values[name].dest_type = dest_type
        self._mark_modified(module_name)

    def _set_ref(
        self,
        module_name: str,
        container: EcucContainerValue,
        name: str,
        value_ref: str,
        *,
        dest_type: str = "ECUC-REFERENCE-DEF",
        value_ref_dest: str = "ECUC-CONTAINER-VALUE",
        def_path: Optional[str] = None,
    ) -> None:
        self._check_editable(module_name, container, name)
        dref = def_path or f"{(container.definition_ref or self._module_base_def(module_name)).rstrip('/')}/{name}"
        container.set_reference_value(
            name,
            value_ref,
            dref,
            dest_type=dest_type,
            value_ref_dest=value_ref_dest,
        )
        self._mark_modified(module_name)

    def _append_ref(
        self,
        module_name: str,
        container: EcucContainerValue,
        name: str,
        value_ref: str,
        *,
        dest_type: str = "ECUC-REFERENCE-DEF",
        value_ref_dest: str = "ECUC-CONTAINER-VALUE",
    ) -> None:
        """Append ``value_ref`` to single or multi ``reference_values`` safely without duplicates."""
        existing = _get_all_refs(container, name)
        if any((r.value_ref or "").strip().rstrip("/") == value_ref.strip().rstrip("/") for r in existing):
            return
        self._check_editable(module_name, container, name)
        dref = f"{(container.definition_ref or self._module_base_def(module_name)).rstrip('/')}/{name}"
        if not existing:
            container.set_reference_value(
                name, value_ref, dref, dest_type=dest_type, value_ref_dest=value_ref_dest
            )
        else:
            if name in container.reference_values and name not in container.multi_reference_values:
                first = container.reference_values.pop(name)
                first.index = 0
                container.multi_reference_values[name] = [first]
            idx = len(container.multi_reference_values.get(name, []))
            container.add_multi_reference_value(
                name,
                value_ref,
                dref,
                index=idx,
                dest_type=dest_type,
                value_ref_dest=value_ref_dest,
            )
        self._mark_modified(module_name)

    def _refresh_project_references(self) -> None:
        if self.project is None:
            return
        resolve_fn = getattr(self.project, "resolve_all_references", None)
        if callable(resolve_fn):
            try:
                resolve_fn(force=True)
            except Exception:
                pass
        build_fn = getattr(self.project, "build_reverse_reference_index", None)
        if callable(build_fn):
            try:
                build_fn()
            except Exception:
                pass

    def capture_snapshots(self) -> Dict[str, Any]:
        """Capture isolated snapshots of all loaded communication modules and matrix baseline."""
        from .update_workflow import (
            BASELINE_DIRTY_SENTINEL,
            BASELINE_SENTINEL,
            EXTRACT_SYNC_DIR_SENTINEL,
            EXTRACT_SYNC_RAN_SENTINEL,
            load_comm_matrix_baseline,
        )

        snaps: Dict[str, Any] = {}
        for mod in COMM_MODULES:
            cfg = self._cfg(mod)
            if cfg is not None:
                snaps[mod] = snapshot_rte_config(cfg)
        if self.project is not None:
            snaps[BASELINE_SENTINEL] = copy.deepcopy(load_comm_matrix_baseline(self.project))
            snaps[BASELINE_DIRTY_SENTINEL] = bool(getattr(self.project, "comm_matrix_baseline_dirty", False))
            snaps[EXTRACT_SYNC_RAN_SENTINEL] = bool(getattr(self.project, "communication_extract_sync_ran", False))
            snaps[EXTRACT_SYNC_DIR_SENTINEL] = getattr(self.project, "communication_extract_sync_dir", None)
        return snaps

    def restore_snapshots(self, snapshots: Dict[str, Any]) -> None:
        """Restore all captured communication modules, matrix baseline, and references."""
        from .update_workflow import (
            BASELINE_DIRTY_SENTINEL,
            BASELINE_SENTINEL,
            EXTRACT_SYNC_DIR_SENTINEL,
            EXTRACT_SYNC_RAN_SENTINEL,
            set_project_comm_baseline,
        )

        if not snapshots:
            return
        sentinels = (
            BASELINE_SENTINEL,
            BASELINE_DIRTY_SENTINEL,
            EXTRACT_SYNC_RAN_SENTINEL,
            EXTRACT_SYNC_DIR_SENTINEL,
        )
        for mod, snap in snapshots.items():
            if mod in sentinels:
                continue
            cfg = self._cfg(mod)
            if cfg is not None and snap is not None:
                restore_rte_config(cfg, snap, project=None)
        if self.project is not None:
            if BASELINE_SENTINEL in snapshots:
                set_project_comm_baseline(self.project, snapshots[BASELINE_SENTINEL])
                if BASELINE_DIRTY_SENTINEL in snapshots:
                    setattr(self.project, "comm_matrix_baseline_dirty", bool(snapshots[BASELINE_DIRTY_SENTINEL]))
            if EXTRACT_SYNC_RAN_SENTINEL in snapshots:
                setattr(self.project, "communication_extract_sync_ran", bool(snapshots[EXTRACT_SYNC_RAN_SENTINEL]))
            if EXTRACT_SYNC_DIR_SENTINEL in snapshots:
                setattr(self.project, "communication_extract_sync_dir", snapshots[EXTRACT_SYNC_DIR_SENTINEL])
        self._refresh_project_references()

    def _resolve_target_exists(self, ref_val: Optional[EcucReferenceValue], expected_mod: str) -> bool:
        if ref_val is None or not (ref_val.value_ref or "").strip():
            return False
        if self._cfg(expected_mod) is None:
            return True  # target module isn't loaded at all; avoid blaming broken internal link
        if getattr(ref_val, "is_resolved", False) and getattr(ref_val, "target", None) is not None:
            return True
        get_inst = getattr(self.project, "get_instance_by_path", None)
        if callable(get_inst) and get_inst(ref_val.value_ref) is not None:
            return True
        return False

    # ------------------------------------------------------------------
    # Tab 1: Channels
    # ------------------------------------------------------------------

    def list_channel_rows(self) -> List[CommChannelRow]:
        """Aggregate channel topology across ComM, CanSM, CanIf, Can, and CanTrcv."""
        comm_channels = {
            c.short_name: c for c in _iter_containers_by_def(self._cfg("ComM"), "ComMChannel")
        }
        cansm_nets = list(_iter_containers_by_def(self._cfg("CanSM"), "CanSMManagerNetwork"))
        canif_ctrls = {
            c.short_name: c for c in _iter_containers_by_def(self._cfg("CanIf"), "CanIfCtrlCfg")
        }
        canif_trcvs = {
            c.short_name: c for c in _iter_containers_by_def(self._cfg("CanIf"), "CanIfTrcvCfg")
        }
        can_ctrls = {
            c.short_name: c for c in _iter_containers_by_def(self._cfg("Can"), "CanController")
        }
        cantrcv_chs = {
            c.short_name: c for c in _iter_containers_by_def(self._cfg("CanTrcv"), "CanTrcvChannel")
        }

        cansm_by_canif_ctrl: Dict[str, EcucContainerValue] = {}
        cansm_by_comm_ch: Dict[str, EcucContainerValue] = {}
        for net in cansm_nets:
            comm_leaf = _ref_leaf(net, "CanSMComMNetworkHandleRef")
            if comm_leaf:
                cansm_by_comm_ch[comm_leaf] = net
            for sub in getattr(net, "sub_containers", []) or []:
                if _ar_leaf(getattr(sub, "definition_ref", None)) == "CanSMController":
                    ctrl_leaf = _ref_leaf(sub, "CanSMControllerId")
                    if ctrl_leaf:
                        cansm_by_canif_ctrl[ctrl_leaf] = net

        rows: List[CommChannelRow] = []
        used_comm: Set[str] = set()
        used_can_ctrls: Set[str] = set()

        def _resolve_ctrl_clock_hz(can_ctrl: Optional[EcucContainerValue]) -> Optional[int]:
            if can_ctrl is None:
                return None
            refs = getattr(can_ctrl, "reference_values", None) or {}
            ref_v = refs.get("CanCpuClockRef")
            if ref_v is None:
                return None
            target = ref_v.target if getattr(ref_v, "is_resolved", False) else None
            if target is None and ref_v.value_ref:
                get_inst = getattr(self.project, "get_instance_by_path", None)
                if callable(get_inst):
                    target = get_inst(ref_v.value_ref)
            if target is None:
                return None
            freq = _param_float(target, "McuClockReferencePointFrequency")
            return int(freq) if freq is not None and freq > 0 else None

        def _compute_baud_from_timing(
            can_ctrl: Optional[EcucContainerValue],
            baud_cfg: Optional[EcucContainerValue],
            *,
            is_fd: bool,
        ) -> Optional[float]:
            if can_ctrl is None or baud_cfg is None:
                return None
            clock_hz = _resolve_ctrl_clock_hz(can_ctrl)
            if clock_hz is None or clock_hz <= 0:
                return None
            presdiv = _param_int(
                baud_cfg,
                "CanControllerFdBaudRatePRESDIV" if is_fd else "CanControllerPRESDIV",
            )
            prop = _param_int(baud_cfg, "CanControllerPropSeg")
            seg1 = _param_int(baud_cfg, "CanControllerSeg1")
            seg2 = _param_int(baud_cfg, "CanControllerSeg2")
            if presdiv is None or prop is None or seg1 is None or seg2 is None:
                return None
            tq = prop + seg1 + seg2 + 3
            if presdiv < 0 or tq <= 0:
                return None
            return round(clock_hz / ((presdiv + 1) * tq) / 1000.0, 2)

        def _extract_baud(can_ctrl: Optional[EcucContainerValue]) -> Tuple[Optional[float], Optional[float], bool]:
            if can_ctrl is None:
                return None, None, False
            default_baud_leaf = _ref_leaf(can_ctrl, "CanControllerDefaultBaudrate")
            baud_cfg: Optional[EcucContainerValue] = None
            for sub in getattr(can_ctrl, "sub_containers", []) or []:
                if _ar_leaf(getattr(sub, "definition_ref", None)) == "CanControllerBaudrateConfig":
                    if not default_baud_leaf or sub.short_name == default_baud_leaf:
                        baud_cfg = sub
                        break
                    if baud_cfg is None:
                        baud_cfg = sub
            if baud_cfg is None:
                return None, None, False
            arb = _param_float(baud_cfg, "CanControllerBaudRate")
            arb_estimated = False
            if arb is None or arb <= 0:
                est = _compute_baud_from_timing(can_ctrl, baud_cfg, is_fd=False)
                if est is not None and est > 0:
                    arb = est
                    arb_estimated = True
            fd = None
            for sub in getattr(baud_cfg, "sub_containers", []) or []:
                if _ar_leaf(getattr(sub, "definition_ref", None)) == "CanControllerFdBaudrateConfig":
                    fd = _param_float(sub, "CanControllerFdBaudRate")
                    if fd is None or fd <= 0:
                        est_fd = _compute_baud_from_timing(can_ctrl, sub, is_fd=True)
                        if est_fd is not None and est_fd > 0:
                            fd = est_fd
                    break
            return arb, fd, arb_estimated

        for ctrl_name, canif_ctrl in sorted(canif_ctrls.items()):
            cansm_net = cansm_by_canif_ctrl.get(ctrl_name)
            comm_leaf = _ref_leaf(cansm_net, "CanSMComMNetworkHandleRef")
            comm_ch = comm_channels.get(comm_leaf)
            if comm_ch is not None:
                used_comm.add(comm_ch.short_name)

            can_ctrl_leaf = _ref_leaf(canif_ctrl, "CanIfCtrlCanCtrlRef")
            can_ctrl = can_ctrls.get(can_ctrl_leaf)
            if can_ctrl is not None:
                used_can_ctrls.add(can_ctrl.short_name)

            trcv_cfg_leaf = _ref_leaf(canif_ctrl, "CanIfCtrlTrcvCfgRef") or _ref_leaf(cansm_net, "CanSMTransceiverId")
            canif_trcv = canif_trcvs.get(trcv_cfg_leaf)
            cantrcv_leaf = _ref_leaf(canif_trcv, "CanIfTrcvCanTrcvRef")
            cantrcv_ch = cantrcv_chs.get(cantrcv_leaf)

            nm_variant = "-"
            if comm_ch is not None:
                for sub in getattr(comm_ch, "sub_containers", []) or []:
                    if _ar_leaf(getattr(sub, "definition_ref", None)) == "ComMNetworkManagement":
                        nm_variant = _param_str(sub, "ComMNmVariant", "-")
                        break

            arb_baud, fd_baud, baud_estimated = _extract_baud(can_ctrl)

            broken = False
            can_ref_v = canif_ctrl.reference_values.get("CanIfCtrlCanCtrlRef")
            if self._cfg("Can") is not None and (
                can_ref_v is None or not self._resolve_target_exists(can_ref_v, "Can")
            ):
                broken = True
            if cansm_net is not None and self._cfg("ComM") is not None:
                comm_ref_v = cansm_net.reference_values.get("CanSMComMNetworkHandleRef")
                if comm_ref_v is None or not self._resolve_target_exists(comm_ref_v, "ComM"):
                    broken = True

            primary_path = (
                _container_path("ComM", comm_ch)
                if comm_ch is not None
                else _container_path("CanIf", canif_ctrl)
            )
            rows.append(
                CommChannelRow(
                    channel_name=comm_ch.short_name if comm_ch is not None else ctrl_name,
                    bus_type=_param_str(comm_ch, "ComMBusType", "CAN"),
                    comm_channel_id=_param_int(comm_ch, "ComMChannelId") if comm_ch else _param_int(canif_ctrl, "CanIfCtrlId"),
                    nm_variant=nm_variant,
                    cansm_network_name=cansm_net.short_name if cansm_net else "",
                    canif_ctrl_name=ctrl_name,
                    can_controller_name=can_ctrl.short_name if can_ctrl else can_ctrl_leaf,
                    hardware_channel=_param_str(can_ctrl, "CanHardwareChannel", ""),
                    baudrate_kbps=arb_baud,
                    fd_baudrate_kbps=fd_baud,
                    baudrate_estimated=baud_estimated,
                    rx_processing=_param_str(can_ctrl, "CanRxProcessing", ""),
                    tx_processing=_param_str(can_ctrl, "CanTxProcessing", ""),
                    trcv_channel_name=cantrcv_ch.short_name if cantrcv_ch else cantrcv_leaf,
                    trcv_init_state=_param_str(cantrcv_ch, "CanTrcvInitState", ""),
                    trcv_max_baudrate=_param_int(cantrcv_ch, "CanTrcvMaxBaudrate"),
                    has_broken_link=broken,
                    primary_container_path=primary_path,
                )
            )

        for comm_name, comm_ch in sorted(comm_channels.items()):
            if comm_name in used_comm:
                continue
            cansm_net = cansm_by_comm_ch.get(comm_name)
            nm_variant = "-"
            for sub in getattr(comm_ch, "sub_containers", []) or []:
                if _ar_leaf(getattr(sub, "definition_ref", None)) == "ComMNetworkManagement":
                    nm_variant = _param_str(sub, "ComMNmVariant", "-")
                    break
            rows.append(
                CommChannelRow(
                    channel_name=comm_name,
                    bus_type=_param_str(comm_ch, "ComMBusType", "CAN"),
                    comm_channel_id=_param_int(comm_ch, "ComMChannelId"),
                    nm_variant=nm_variant,
                    cansm_network_name=cansm_net.short_name if cansm_net else "",
                    has_broken_link=bool(self._cfg("CanSM") is not None and cansm_net is None and "CAN" in _param_str(comm_ch, "ComMBusType", "CAN").upper()),
                    primary_container_path=_container_path("ComM", comm_ch),
                )
            )

        for ctrl_name, can_ctrl in sorted(can_ctrls.items()):
            if ctrl_name in used_can_ctrls:
                continue
            arb_baud, fd_baud, baud_estimated = _extract_baud(can_ctrl)
            rows.append(
                CommChannelRow(
                    channel_name=ctrl_name,
                    bus_type="CAN",
                    comm_channel_id=_param_int(can_ctrl, "CanControllerId"),
                    can_controller_name=ctrl_name,
                    hardware_channel=_param_str(can_ctrl, "CanHardwareChannel", ""),
                    baudrate_kbps=arb_baud,
                    fd_baudrate_kbps=fd_baud,
                    baudrate_estimated=baud_estimated,
                    rx_processing=_param_str(can_ctrl, "CanRxProcessing", ""),
                    tx_processing=_param_str(can_ctrl, "CanTxProcessing", ""),
                    primary_container_path=_container_path("Can", can_ctrl),
                )
            )

        # Ethernet channels: driven by EthSMNetwork containers
        from .ethsm import list_ethsm_network_rows as _list_ethsm  # lazy import avoids circular
        ethsm_rows = _list_ethsm(self) if self._cfg("EthSM") is not None else []
        used_eth_comm: Set[str] = {r.network_name for r in ethsm_rows if r.network_name}

        for eth_row in ethsm_rows:
            comm_name = eth_row.network_name
            comm_ch_obj = comm_channels.get(comm_name)
            comm_id = _param_int(comm_ch_obj, "ComMChannelId") if comm_ch_obj is not None else None
            rows.append(
                CommChannelRow(
                    channel_name=comm_name,
                    bus_type="COMM_BUS_TYPE_ETH",
                    comm_channel_id=comm_id,
                    nm_variant="-",
                    cansm_network_name=eth_row.network_name,
                    canif_ctrl_name="",
                    can_controller_name="",
                    hardware_channel="",
                    has_broken_link=eth_row.has_broken_link,
                    primary_container_path=eth_row.container_path,
                )
            )

        # Orphan ETH ComM channels: ComMBusType=COMM_BUS_TYPE_ETH but no EthSMNetwork
        for comm_name, comm_ch in sorted(comm_channels.items()):
            if comm_name in used_comm or comm_name in used_eth_comm:
                continue
            bus_type_raw = _param_str(comm_ch, "ComMBusType", "")
            if "ETH" not in bus_type_raw.upper():
                continue
            rows.append(
                CommChannelRow(
                    channel_name=comm_name,
                    bus_type=bus_type_raw or "COMM_BUS_TYPE_ETH",
                    comm_channel_id=_param_int(comm_ch, "ComMChannelId"),
                    has_broken_link=bool(self._cfg("EthSM") is not None),
                    primary_container_path=_container_path("ComM", comm_ch),
                )
            )

        return rows

    # ------------------------------------------------------------------
    # Internal ECUC chain indexing
    # ------------------------------------------------------------------

    def _index_ecuc_pdus(self) -> Dict[str, EcucContainerValue]:
        return {c.short_name: c for c in _iter_containers_by_def(self._cfg("EcuC"), "Pdu")}

    @staticmethod
    def _extract_com_tx_timing(com_ipdu: Optional[EcucContainerValue]) -> Tuple[str, Optional[float]]:
        if com_ipdu is None:
            return "", None
        for sub in getattr(com_ipdu, "sub_containers", []) or []:
            if _ar_leaf(getattr(sub, "definition_ref", None)) != "ComTxIPdu":
                continue
            for tm_parent in getattr(sub, "sub_containers", []) or []:
                if _ar_leaf(getattr(tm_parent, "definition_ref", None)) == "ComTxModeTrue":
                    for tm in getattr(tm_parent, "sub_containers", []) or []:
                        if _ar_leaf(getattr(tm, "definition_ref", None)) == "ComTxMode":
                            mode = _param_str(tm, "ComTxModeMode", "")
                            period_sec = _param_float(tm, "ComTxModeTimePeriod")
                            cycle_ms = round(period_sec * 1000.0, 6) if period_sec is not None else None
                            return mode, cycle_ms
        return "", None

    def _channel_by_canif_ctrl(self) -> Dict[str, str]:
        mapping: Dict[str, str] = {}
        for row in self.list_channel_rows():
            if row.canif_ctrl_name:
                mapping[row.canif_ctrl_name] = row.channel_name
        return mapping

    # ------------------------------------------------------------------
    # Tab 2: Messages & End-to-End Chains
    # ------------------------------------------------------------------

    def _collect_intermediate_bridge_pdus(
        self, routing_rows: Optional[Sequence[PduRRoutingRow]] = None
    ) -> Set[str]:
        """Return EcuC PDU names belonging to or PduR-linked to IpduM/SecOC bridges."""
        from .ipdum_secoc import collect_ipdum_pdu_names, collect_secoc_pdu_names

        bridged = collect_ipdum_pdu_names(self) | collect_secoc_pdu_names(self)
        if not bridged:
            return set()
        linked = set(bridged)
        rows_iter = routing_rows if routing_rows is not None else self.list_pdur_routing_rows()
        for rr in rows_iter:
            if rr.has_broken_ref:
                continue
            if rr.src_pdu_name in bridged and rr.dest_pdu_name:
                linked.add(rr.dest_pdu_name)
            if rr.dest_pdu_name in bridged and rr.src_pdu_name:
                linked.add(rr.src_pdu_name)
        return linked

    def list_message_rows(self) -> List[CommMessageRow]:
        """Aggregate TX/RX CAN messages and diagnostic TP PDUs end-to-end."""
        ecuc_pdus = self._index_ecuc_pdus()
        routing_rows = self.list_pdur_routing_rows()
        com_ipdus = list(_iter_containers_by_def(self._cfg("Com"), "ComIPdu"))
        canif_tx = list(_iter_containers_by_def(self._cfg("CanIf"), "CanIfTxPduCfg"))
        canif_rx = list(_iter_containers_by_def(self._cfg("CanIf"), "CanIfRxPduCfg"))

        com_by_pdu: Dict[str, EcucContainerValue] = {}
        for ipdu in com_ipdus:
            pdu_leaf = _ref_leaf(ipdu, "ComPduIdRef")
            if pdu_leaf:
                com_by_pdu[pdu_leaf] = ipdu

        pdur_by_src: Dict[str, List[PduRRoutingRow]] = {}
        pdur_by_dest: Dict[str, List[PduRRoutingRow]] = {}
        for rr in routing_rows:
            if rr.src_pdu_name:
                pdur_by_src.setdefault(rr.src_pdu_name, []).append(rr)
            if rr.dest_pdu_name:
                pdur_by_dest.setdefault(rr.dest_pdu_name, []).append(rr)

        # Map CanTp NSDU by NPDU leaf
        cantp_by_npdu: Dict[str, str] = {}
        cantp_cfg = self._cfg("CanTp")
        for nsdu_def in ("CanTpRxNSdu", "CanTpTxNSdu"):
            for nsdu in _iter_containers_by_def(cantp_cfg, nsdu_def):
                for sub in getattr(nsdu, "sub_containers", []) or []:
                    for r in getattr(sub, "reference_values", {}).values():
                        if r.value_ref:
                            cantp_by_npdu.setdefault(_ar_leaf(r.value_ref), nsdu.short_name)

        # Resolve CanIf buffer -> HTH -> Ctrl and HRH -> Ctrl
        ctrl_channel = self._channel_by_canif_ctrl()
        hth_ctrl: Dict[str, str] = {
            c.short_name: _ref_leaf(c, "CanIfHthCanCtrlIdRef")
            for c in _iter_containers_by_def(self._cfg("CanIf"), "CanIfHthCfg")
        }
        hrh_ctrl: Dict[str, str] = {
            c.short_name: _ref_leaf(c, "CanIfHrhCanCtrlIdRef")
            for c in _iter_containers_by_def(self._cfg("CanIf"), "CanIfHrhCfg")
        }
        buf_ctrl: Dict[str, str] = {}
        for buf in _iter_containers_by_def(self._cfg("CanIf"), "CanIfBufferCfg"):
            hth_leaf = _ref_leaf(buf, "CanIfBufferHthRef")
            if hth_leaf in hth_ctrl:
                buf_ctrl[buf.short_name] = hth_ctrl[hth_leaf]

        rows: List[CommMessageRow] = []
        visited_com: Set[str] = set()
        linked_to_bridge = self._collect_intermediate_bridge_pdus(routing_rows)

        def _make_canif_row(direction: str, pdu_cfg: EcucContainerValue) -> CommMessageRow:
            if direction == "TX":
                can_id = _param_int(pdu_cfg, "CanIfTxPduCanId")
                can_id_type = _param_str(pdu_cfg, "CanIfTxPduCanIdType", "STANDARD_CAN")
                dlc = _param_int(pdu_cfg, "CanIfTxPduDlc")
                hid = _param_int(pdu_cfg, "CanIfTxPduId")
                lower_pdu_leaf = _ref_leaf(pdu_cfg, "CanIfTxPduRef")
                ul = _param_str(pdu_cfg, "CanIfTxPduUserTxConfirmationUL", "")
                ctrl_name = buf_ctrl.get(_ref_leaf(pdu_cfg, "CanIfTxPduBufferRef"), "")
                routings = pdur_by_dest.get(lower_pdu_leaf, [])
                routing = next((rr for rr in routings if rr.src_pdu_name in com_by_pdu), routings[0] if routings else None)
                upper_pdu_leaf = routing.src_pdu_name if routing else lower_pdu_leaf
                peer_mod = routing.src_module if routing else ""
            else:
                can_id = _param_int(pdu_cfg, "CanIfRxPduCanId")
                can_id_type = _param_str(pdu_cfg, "CanIfRxPduCanIdType", "STANDARD_CAN")
                dlc = _param_int(pdu_cfg, "CanIfRxPduDlc")
                hid = _param_int(pdu_cfg, "CanIfRxPduId")
                lower_pdu_leaf = _ref_leaf(pdu_cfg, "CanIfRxPduRef")
                ul = _param_str(pdu_cfg, "CanIfRxPduUserRxIndicationUL", "")
                ctrl_name = hrh_ctrl.get(_ref_leaf(pdu_cfg, "CanIfRxPduHrhIdRef"), "")
                routings = pdur_by_src.get(lower_pdu_leaf, [])
                routing = next((rr for rr in routings if rr.dest_pdu_name in com_by_pdu), routings[0] if routings else None)
                upper_pdu_leaf = routing.dest_pdu_name if routing else lower_pdu_leaf
                peer_mod = routing.dest_module if routing else ""
                for rr in routings:
                    c_ipdu = com_by_pdu.get(rr.dest_pdu_name)
                    if c_ipdu is not None:
                        visited_com.add(c_ipdu.short_name)

            cantp_nsdu = cantp_by_npdu.get(lower_pdu_leaf, "")
            is_tp = ("TP" in ul.upper()) or bool(cantp_nsdu)

            com_ipdu = com_by_pdu.get(upper_pdu_leaf) or com_by_pdu.get(lower_pdu_leaf)
            if com_ipdu is not None:
                visited_com.add(com_ipdu.short_name)

            lower_len = _param_int(ecuc_pdus.get(lower_pdu_leaf), "PduLength")
            upper_len = _param_int(ecuc_pdus.get(upper_pdu_leaf), "PduLength")
            ecuc_len = lower_len if lower_len is not None else upper_len

            tx_mode, cycle_ms = ("", None)
            if direction == "TX" and com_ipdu is not None:
                tx_mode, cycle_ms = self._extract_com_tx_timing(com_ipdu)

            sig_count = len(_get_all_refs(com_ipdu, "ComIPduSignalRef")) if com_ipdu is not None else 0
            channel = (
                ctrl_channel.get(ctrl_name, "")
                or _ref_leaf(com_ipdu, "ComIPduChannelRef")
                or ctrl_name
            )

            len_mismatch = False
            if dlc is not None:
                if lower_len is not None and dlc != lower_len:
                    len_mismatch = True
                if upper_len is not None and dlc != upper_len:
                    len_mismatch = True
            if lower_len is not None and upper_len is not None and lower_len != upper_len:
                len_mismatch = True
            if direction == "RX" and routings:
                for rr in routings:
                    d_len = _param_int(ecuc_pdus.get(rr.dest_pdu_name), "PduLength")
                    if d_len is not None:
                        if dlc is not None and dlc != d_len:
                            len_mismatch = True
                        if lower_len is not None and lower_len != d_len:
                            len_mismatch = True

            is_gateway = bool(
                not is_tp
                and com_ipdu is None
                and routing is not None
                and not routing.has_broken_ref
                and ((peer_mod and peer_mod.lower() != "com") or (lower_pdu_leaf in linked_to_bridge))
            )
            any_broken_routing = any(rr.has_broken_ref for rr in routings)
            broken_chain = bool(
                any_broken_routing
                or (not lower_pdu_leaf or (self._cfg("EcuC") is not None and lower_pdu_leaf not in ecuc_pdus))
                or (
                    not is_tp
                    and not is_gateway
                    and "PDUR" in ul.upper()
                    and (routing is None or (self._cfg("Com") is not None and com_ipdu is None))
                )
            )

            category = (
                "DIAG_TP"
                if is_tp
                else ("GATEWAY" if is_gateway else ("ORPHAN" if (com_ipdu is None and self._cfg("Com") is not None) else "COM"))
            )
            return CommMessageRow(
                direction=direction,
                category=category,
                name=com_ipdu.short_name if com_ipdu is not None else pdu_cfg.short_name,
                can_id=can_id,
                can_id_type=can_id_type,
                canif_dlc=dlc,
                ecuc_pdu_length=ecuc_len,
                tx_mode=tx_mode,
                cycle_time_ms=cycle_ms,
                channel_name=channel,
                signal_count=sig_count,
                canif_pdu_name=pdu_cfg.short_name,
                canif_pdu_path=_container_path("CanIf", pdu_cfg),
                canif_handle_id=hid,
                ecuc_lower_pdu_name=lower_pdu_leaf,
                ecuc_lower_length=lower_len,
                ecuc_upper_pdu_name=upper_pdu_leaf if routing else "",
                ecuc_upper_length=upper_len if routing else None,
                pdur_path_name=routing.path_name if routing else "",
                com_ipdu_name=com_ipdu.short_name if com_ipdu is not None else "",
                com_ipdu_path=_container_path("Com", com_ipdu) if com_ipdu is not None else "",
                com_handle_id=_param_int(com_ipdu, "ComIPduHandleId") if com_ipdu is not None else None,
                cantp_nsdu_name=cantp_nsdu,
                has_length_mismatch=len_mismatch,
                has_broken_chain=broken_chain,
                primary_container_path=_container_path("CanIf", pdu_cfg),
            )

        for pdu_cfg in canif_tx:
            rows.append(_make_canif_row("TX", pdu_cfg))
        for pdu_cfg in canif_rx:
            rows.append(_make_canif_row("RX", pdu_cfg))

        for ipdu in com_ipdus:
            if ipdu.short_name in visited_com:
                continue
            dir_raw = _param_str(ipdu, "ComIPduDirection", "SEND").upper()
            direction = "RX" if "REC" in dir_raw or dir_raw == "RX" else "TX"
            pdu_leaf = _ref_leaf(ipdu, "ComPduIdRef")
            upper_len = _param_int(ecuc_pdus.get(pdu_leaf), "PduLength")
            tx_mode, cycle_ms = self._extract_com_tx_timing(ipdu) if direction == "TX" else ("", None)
            cand_routes = pdur_by_src.get(pdu_leaf, []) if direction == "TX" else pdur_by_dest.get(pdu_leaf, [])
            routing = cand_routes[0] if cand_routes else None
            is_bridged = bool(pdu_leaf and pdu_leaf in linked_to_bridge)
            rows.append(
                CommMessageRow(
                    direction=direction,
                    category="COM" if is_bridged else "ORPHAN",
                    name=ipdu.short_name,
                    ecuc_pdu_length=upper_len,
                    tx_mode=tx_mode,
                    cycle_time_ms=cycle_ms,
                    channel_name=_ref_leaf(ipdu, "ComIPduChannelRef"),
                    signal_count=len(_get_all_refs(ipdu, "ComIPduSignalRef")),
                    ecuc_upper_pdu_name=pdu_leaf,
                    ecuc_upper_length=upper_len,
                    pdur_path_name=routing.path_name if routing else "",
                    com_ipdu_name=ipdu.short_name,
                    com_ipdu_path=_container_path("Com", ipdu),
                    com_handle_id=_param_int(ipdu, "ComIPduHandleId"),
                    has_broken_chain=not is_bridged,
                    primary_container_path=_container_path("Com", ipdu),
                )
            )

        self._annotate_message_conflicts(rows)
        rows.sort(key=lambda r: (0 if r.category != "ORPHAN" else 1, r.direction, r.can_id if r.can_id is not None else 0xFFFFFFFF, r.name))
        return rows

    def _annotate_message_conflicts(self, rows: List[CommMessageRow]) -> None:
        """Flag CAN ID and HandleId duplicates on message rows to match collect_diagnostics()."""
        # CAN ID duplicates (same key as collect_diagnostics Rule 2)
        seen_ids: Dict[Tuple[str, str, bool, int], List[CommMessageRow]] = {}
        for r in rows:
            if not r.canif_pdu_name or r.can_id is None:
                continue
            is_ext = "EXTENDED" in (r.can_id_type or "").upper()
            seen_ids.setdefault((r.direction, r.channel_name or "", is_ext, r.can_id), []).append(r)
        for dup_list in seen_ids.values():
            if len(dup_list) > 1:
                for r in dup_list:
                    r.has_can_id_duplicate = True

        # HandleId duplicates across CanIf / PduR / Com namespaces (same buckets as Rule 10)
        def _dup_items(containers: Iterable[EcucContainerValue], pname: str) -> List[EcucContainerValue]:
            by_id: Dict[int, List[EcucContainerValue]] = {}
            for c in containers:
                hid = _param_int(c, pname)
                if hid is not None:
                    by_id.setdefault(hid, []).append(c)
            dups: List[EcucContainerValue] = []
            for items in by_id.values():
                if len(items) > 1:
                    dups.extend(items)
            return dups

        dup_canif_tx: Set[str] = set()
        dup_canif_rx: Set[str] = set()
        if self._cfg("CanIf") is not None:
            canif_cfg = self._cfg("CanIf")
            dup_canif_tx = {
                c.short_name
                for c in _dup_items(_iter_containers_by_def(canif_cfg, "CanIfTxPduCfg"), "CanIfTxPduId")
            }
            dup_canif_rx = {
                c.short_name
                for c in _dup_items(_iter_containers_by_def(canif_cfg, "CanIfRxPduCfg"), "CanIfRxPduId")
            }

        dup_pdur_paths: Set[str] = set()
        if self._cfg("PduR") is not None:
            src_check_groups, _, dest_groups = self._group_pdur_handle_containers(self._cfg("PduR"))
            for group in src_check_groups.values():
                for c in _dup_items(group, "PduRSourcePduHandleId"):
                    parent = getattr(c, "parent", None)
                    if parent is not None and _ar_leaf(getattr(parent, "definition_ref", None)) == "PduRRoutingPath":
                        dup_pdur_paths.add(parent.short_name)
            for group in dest_groups.values():
                for c in _dup_items(group, "PduRDestPduHandleId"):
                    parent = getattr(c, "parent", None)
                    if parent is not None and _ar_leaf(getattr(parent, "definition_ref", None)) == "PduRRoutingPath":
                        dup_pdur_paths.add(parent.short_name)

        dup_com_ipdus: Set[str] = set()
        if self._cfg("Com") is not None:
            ipdu_by_dir, sig_by_dir = self._group_com_handle_containers(self._cfg("Com"))
            _, _, sig_to_ipdu, _ = self._collect_ipdu_signals()
            for group in ipdu_by_dir.values():
                for c in _dup_items(group, "ComIPduHandleId"):
                    dup_com_ipdus.add(c.short_name)
            for group in sig_by_dir.values():
                for c in _dup_items(group, "ComHandleId"):
                    parent_name = sig_to_ipdu.get(c.short_name, "")
                    if parent_name:
                        dup_com_ipdus.add(parent_name)

        for r in rows:
            if (
                (r.direction == "TX" and r.canif_pdu_name in dup_canif_tx)
                or (r.direction == "RX" and r.canif_pdu_name in dup_canif_rx)
                or (r.pdur_path_name and r.pdur_path_name in dup_pdur_paths)
                or (r.com_ipdu_name and r.com_ipdu_name in dup_com_ipdus)
            ):
                r.has_handle_id_duplicate = True

    # ------------------------------------------------------------------
    # Tab 3: Signals & Motorola/Intel Bit Grid
    # ------------------------------------------------------------------

    def _ipdu_byte_length_map(self) -> Dict[str, Optional[int]]:
        lengths: Dict[str, Optional[int]] = {}
        for msg in self.list_message_rows():
            if not msg.com_ipdu_name:
                continue
            cand = msg.ecuc_upper_length if msg.ecuc_upper_length is not None else msg.canif_dlc
            if cand is None:
                cand = msg.ecuc_pdu_length
            lengths[msg.com_ipdu_name] = cand
        return lengths

    def _collect_ipdu_signals(self) -> Tuple[Dict[str, EcucContainerValue], Dict[str, List[EcucContainerValue]], Dict[str, str], Dict[str, str]]:
        com_cfg = self._cfg("Com")
        signals_by_name: Dict[str, EcucContainerValue] = {
            s.short_name: s for s in _iter_containers_by_def(com_cfg, "ComSignal")
        }
        ipdu_signals: Dict[str, List[EcucContainerValue]] = {}
        sig_to_ipdu: Dict[str, str] = {}
        ipdu_dir: Dict[str, str] = {}

        for ipdu in _iter_containers_by_def(com_cfg, "ComIPdu"):
            dir_raw = _param_str(ipdu, "ComIPduDirection", "SEND").upper()
            ipdu_dir[ipdu.short_name] = "RX" if ("REC" in dir_raw or dir_raw == "RX") else "TX"
            attached: List[EcucContainerValue] = []
            seen_s: Set[str] = set()
            for ref_val in _get_all_refs(ipdu, "ComIPduSignalRef"):
                s_leaf = _ar_leaf(ref_val.value_ref)
                sig_c = signals_by_name.get(s_leaf)
                if sig_c is not None and s_leaf not in seen_s:
                    seen_s.add(s_leaf)
                    attached.append(sig_c)
                    sig_to_ipdu.setdefault(s_leaf, ipdu.short_name)
            ipdu_signals[ipdu.short_name] = attached

        return signals_by_name, ipdu_signals, sig_to_ipdu, ipdu_dir

    def list_signal_rows(self, ipdu_name: Optional[str] = None) -> List[CommSignalRow]:
        """List all ComSignals with parent ComIPdu and bit-layout conflict status."""
        signals_by_name, ipdu_signals, sig_to_ipdu, ipdu_dir = self._collect_ipdu_signals()
        len_by_ipdu = self._ipdu_byte_length_map()

        overlap_by_ipdu: Dict[str, Set[str]] = {}
        oob_by_ipdu: Dict[str, Set[str]] = {}
        for pname, sigs in ipdu_signals.items():
            specs = [
                (
                    s.short_name,
                    _param_int(s, "ComBitPosition"),
                    _param_int(s, "ComBitSize"),
                    _param_str(s, "ComSignalEndianness", "BIG_ENDIAN"),
                )
                for s in sigs
            ]
            _, ov, oob = analyze_pdu_bit_layout(specs, len_by_ipdu.get(pname))
            overlap_by_ipdu[pname] = ov
            oob_by_ipdu[pname] = oob

        rows: List[CommSignalRow] = []
        # SWC port surfacing: reverse-lookup effective data mappings by com_signal OR SystemSignal.
        swc_idx = None
        swc_by_com_signal: Dict[str, List[str]] = {}
        swc_by_sys_ref: Dict[str, List[str]] = {}
        swc_by_sys_name: Dict[str, List[str]] = {}
        try:
            from pathlib import Path
            from ...generator.rte.extractor import RteModelExtractor
            from ...generator.rte.swc_parser import SwcSystemIndex

            swc_idx = RteModelExtractor._load_swc_index(self.project)
            if not swc_idx:
                sync_dir = getattr(self.project, "communication_extract_sync_dir", "")
                if sync_dir and Path(sync_dir).is_dir():
                    swc_idx = SwcSystemIndex.load_directory(Path(sync_dir))
            if swc_idx:
                eff = RteModelExtractor.resolve_effective_data_mappings(self.project, swc_idx)
                for (comp, port), m in eff.items():
                    label = f"{comp}/{port}"
                    cs = (m.get("com_signal") or "").strip()
                    if cs:
                        swc_by_com_signal.setdefault(cs, []).append(label)
                    sref = (m.get("system_signal_ref") or "").strip().rstrip("/")
                    if sref:
                        swc_by_sys_ref.setdefault(sref, []).append(label)
                    sname = (m.get("system_signal_name") or "").strip() or _ar_leaf(sref)
                    if sname:
                        swc_by_sys_name.setdefault(sname, []).append(label)
        except Exception:
            swc_idx = None
            swc_by_com_signal = {}
            swc_by_sys_ref = {}
            swc_by_sys_name = {}

        for sig_name in sorted(signals_by_name):
            sig = signals_by_name[sig_name]
            parent_ipdu = sig_to_ipdu.get(sig_name, "")
            if ipdu_name and parent_ipdu != ipdu_name:
                continue
            ov_set = overlap_by_ipdu.get(parent_ipdu, set())
            oob_set = oob_by_ipdu.get(parent_ipdu, set())
            raw_sys_ref = _ref_raw(sig, "ComSystemTemplateSystemSignalRef")
            resolved_sys_ref = (
                swc_idx.resolve_system_signal_for_com_ref(raw_sys_ref)
                if (swc_idx and raw_sys_ref)
                else raw_sys_ref
            )
            resolved_sys_name = _ar_leaf(resolved_sys_ref) if resolved_sys_ref else ""
            swc_labels = (
                swc_by_com_signal.get(sig_name)
                or (swc_by_sys_ref.get(resolved_sys_ref) if resolved_sys_ref else None)
                or (swc_by_sys_ref.get(raw_sys_ref) if raw_sys_ref else None)
                or (swc_by_sys_name.get(resolved_sys_name) if resolved_sys_name else None)
                or []
            )
            rows.append(
                CommSignalRow(
                    signal_name=sig_name,
                    ipdu_name=parent_ipdu,
                    direction=ipdu_dir.get(parent_ipdu, ""),
                    bit_position=_param_int(sig, "ComBitPosition"),
                    bit_size=_param_int(sig, "ComBitSize"),
                    endianness=_param_str(sig, "ComSignalEndianness", "BIG_ENDIAN"),
                    signal_type=_param_str(sig, "ComSignalType", "UINT8"),
                    init_value=_param_str(sig, "ComSignalInitValue", "0"),
                    transfer_property=_param_str(sig, "ComTransferProperty", "PENDING"),
                    timeout_sec=_param_float(sig, "ComTimeout"),
                    handle_id=_param_int(sig, "ComHandleId"),
                    system_signal_ref=resolved_sys_ref,
                    system_signal_name=resolved_sys_name,
                    swc_port=", ".join(sorted(set(swc_labels))),
                    container_path=_container_path("Com", sig),
                    has_overlap=sig_name in ov_set,
                    out_of_bounds=sig_name in oob_set,
                )
            )
        return rows

    def get_ipdu_bit_grid(
        self, ipdu_name: str
    ) -> Tuple[int, Dict[Tuple[int, int], List[str]], Set[str], Set[str]]:
        """Return ``(byte_len, grid, overlapping_signals, oob_signals)`` for ``ipdu_name``."""
        _, ipdu_signals, _, _ = self._collect_ipdu_signals()
        sigs = ipdu_signals.get(ipdu_name, [])
        len_by_ipdu = self._ipdu_byte_length_map()
        pdu_len = len_by_ipdu.get(ipdu_name)
        specs = [
            (
                s.short_name,
                _param_int(s, "ComBitPosition"),
                _param_int(s, "ComBitSize"),
                _param_str(s, "ComSignalEndianness", "BIG_ENDIAN"),
            )
            for s in sigs
        ]
        grid, ov, oob = analyze_pdu_bit_layout(specs, pdu_len)
        max_byte = max((b for (b, _bit) in grid.keys()), default=-1)
        display_len = max(pdu_len if pdu_len is not None else 8, max_byte + 1, 8)
        return display_len, grid, ov, oob

    # ------------------------------------------------------------------
    # Tab 6: Com Signal Groups & E2E
    # ------------------------------------------------------------------

    def list_ipdu_group_rows(self) -> List[ComIPduGroupRow]:
        """List all ``ComIPduGroup`` containers with their member ``ComIPdu`` short-names."""
        com_cfg = self._cfg("Com")
        if com_cfg is None:
            return []
        ipdu_list = list(_iter_containers_by_def(com_cfg, "ComIPdu"))
        ipdu_names = {c.short_name for c in ipdu_list}
        ipdu_dirs = {
            c.short_name: ("RX" if "RECEIVE" in _param_str(c, "ComIPduDirection", "SEND").upper() else "TX")
            for c in ipdu_list
        }
        # AUTOSAR 4.x / MICROSAR stores ComIPduGroupRef on each ComIPdu (many-to-many).
        reverse_members: Dict[str, List[str]] = {}
        for ipdu in ipdu_list:
            for r in _get_all_refs(ipdu, "ComIPduGroupRef"):
                if r.value_ref:
                    gleaf = _ar_leaf(r.value_ref)
                    if gleaf:
                        reverse_members.setdefault(gleaf, []).append(ipdu.short_name)

        rows: List[ComIPduGroupRow] = []
        for grp in _iter_containers_by_def(com_cfg, "ComIPduGroup"):
            legacy_members = [_ar_leaf(r.value_ref) for r in _get_all_refs(grp, "ComIPduRef") if r.value_ref]
            members: List[str] = []
            seen_m: Set[str] = set()
            for m in reverse_members.get(grp.short_name, []) + legacy_members:
                if m and m not in seen_m:
                    seen_m.add(m)
                    members.append(m)
            has_broken = any(m not in ipdu_names for m in members)
            member_dir_set = {ipdu_dirs[m] for m in members if m in ipdu_dirs}
            if len(member_dir_set) == 1:
                direction = next(iter(member_dir_set))
            elif len(member_dir_set) > 1:
                direction = "MIXED"
            else:
                lower = grp.short_name.lower()
                direction = "RX" if "rx" in lower else ("TX" if "tx" in lower else "")
            rows.append(
                ComIPduGroupRow(
                    group_name=grp.short_name,
                    direction=direction,
                    member_ipdus=members,
                    has_broken_member=has_broken,
                    container_path=_container_path("Com", grp),
                )
            )
        return rows

    def list_signal_group_rows(self) -> List[ComSignalGroupRow]:
        """List all ``ComSignalGroup`` containers with members, parent IPdu, and E2E binding."""
        com_cfg = self._cfg("Com")
        if com_cfg is None:
            return []
        signals_by_name = {s.short_name: s for s in _iter_containers_by_def(com_cfg, "ComSignal")}
        ipdu_list = list(_iter_containers_by_def(com_cfg, "ComIPdu"))
        ipdu_by_sig = {
            s: ipdu.short_name
            for ipdu in ipdu_list
            for s in (_ar_leaf(r.value_ref) for r in _get_all_refs(ipdu, "ComIPduSignalRef"))
            if s in signals_by_name
        }
        ipdu_by_sig_group: Dict[str, str] = {}
        for ipdu in ipdu_list:
            for r in _get_all_refs(ipdu, "ComIPduSignalGroupRef"):
                if r.value_ref:
                    sg_leaf = _ar_leaf(r.value_ref)
                    if sg_leaf:
                        ipdu_by_sig_group.setdefault(sg_leaf, ipdu.short_name)
        ipdu_dir = {
            ipdu.short_name: ("RX" if "RECEIVE" in _param_str(ipdu, "ComIPduDirection", "SEND").upper() else "TX")
            for ipdu in ipdu_list
        }
        rows: List[ComSignalGroupRow] = []
        for grp in _iter_containers_by_def(com_cfg, "ComSignalGroup"):
            ref_members = [_ar_leaf(r.value_ref) for r in _get_all_refs(grp, "ComSignalRefs") if r.value_ref]
            sub_group_sigs = [
                sub.short_name
                for sub in (getattr(grp, "sub_containers", []) or [])
                if _ar_leaf(getattr(sub, "definition_ref", None) or "") == "ComGroupSignal"
            ]
            if ref_members:
                members = ref_members
                has_broken = any(m not in signals_by_name for m in ref_members)
            else:
                members = sub_group_sigs
                has_broken = False
            ipdu_name = _ref_leaf(grp, "ComIPduRef")
            if ipdu_name not in ipdu_dir:
                ipdu_name = ipdu_by_sig_group.get(grp.short_name, "") or (
                    ipdu_by_sig.get(members[0], "") if members else ""
                ) or ipdu_name
            e2e = _ref_leaf(grp, "ComE2EMsgRef") or _ref_leaf(grp, "ComSignalGroupE2ERef")
            rows.append(
                ComSignalGroupRow(
                    group_name=grp.short_name,
                    ipdu_name=ipdu_name,
                    direction=ipdu_dir.get(ipdu_name, ""),
                    member_signals=members,
                    e2e_profile_ref=e2e,
                    has_broken_member=has_broken,
                    container_path=_container_path("Com", grp),
                )
            )
        return rows

    def _e2e_profile_choices(self) -> List[str]:
        """Return short-names of E2E profile/transformer containers available to bind."""
        com_cfg = self._cfg("Com")
        if com_cfg is None:
            return []
        candidates: List[str] = []
        for leaf in ("E2EProfile", "E2EConfig", "E2ETransformer", "E2EProfileConfiguration"):
            for c in _iter_containers_by_def(com_cfg, leaf):
                if c.short_name not in candidates:
                    candidates.append(c.short_name)
        # Also surface any sibling module's E2E containers (e.g. E2E module def).
        for mod in ("E2E", "Com"):
            cfg = self._cfg(mod)
            if cfg is None:
                continue
            for leaf in ("E2EProfile", "E2EProfileConfiguration"):
                for c in _iter_containers_by_def(cfg, leaf):
                    if c.short_name not in candidates:
                        candidates.append(c.short_name)
        return sorted(candidates)

    def create_signal_group(self, group_name: str, *, ipdu_name: str = "") -> EcucContainerValue:
        """Create a ``ComSignalGroup`` container under ``ComConfig`` (idempotent)."""
        com_cfg = self._cfg("Com")
        if com_cfg is None:
            raise ValueError("当前工程未加载 Com 模块")
        base = self._module_base_def("Com")
        config = next(iter(_iter_containers_by_def(com_cfg, "ComConfig")), None)
        if config is None:
            self._check_editable("Com", com_cfg, None)
            config = EcucContainerValue(
                short_name="ComConfig",
                definition_ref=f"{base}/ComConfig",
                def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
            )
            com_cfg.add_container(config)
            self._mark_modified("Com")
        existing = next(
            (c for c in _iter_containers_by_def(com_cfg, "ComSignalGroup") if c.short_name == group_name),
            None,
        )
        ipdu_container = next(
            (c for c in _iter_containers_by_def(com_cfg, "ComIPdu") if c.short_name == ipdu_name),
            None,
        )
        if existing is not None:
            if ipdu_container is not None:
                self._set_ref("Com", existing, "ComIPduRef", self._container_ref_path("Com", ipdu_container))
            return existing
        self._check_editable("Com", config, None)
        grp = EcucContainerValue(
            short_name=group_name,
            definition_ref=f"{base}/ComConfig/ComSignalGroup",
            def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        config.add_sub_container(grp)
        if ipdu_container is not None:
            self._set_ref("Com", grp, "ComIPduRef", self._container_ref_path("Com", ipdu_container))
        return grp

    def assign_signal_to_group(self, group_name: str, signal_name: str) -> EcucContainerValue:
        """Append ``signal_name`` to a group's ``ComSignalRefs`` (single→multi safe)."""
        com_cfg = self._cfg("Com")
        if com_cfg is None:
            raise ValueError("当前工程未加载 Com 模块")
        grp = next(
            (c for c in _iter_containers_by_def(com_cfg, "ComSignalGroup") if c.short_name == group_name),
            None,
        )
        if grp is None:
            raise ValueError(f"未找到 ComSignalGroup '{group_name}'")
        sig = next(
            (c for c in _iter_containers_by_def(com_cfg, "ComSignal") if c.short_name == signal_name),
            None,
        )
        if sig is None:
            raise ValueError(f"未找到 ComSignal '{signal_name}'")
        self._append_ref("Com", grp, "ComSignalRefs", self._container_ref_path("Com", sig))
        return grp

    def remove_signal_from_group(self, group_name: str, signal_name: str) -> bool:
        """Remove ``signal_name`` from a group's ``ComSignalRefs`` (including dangling refs)."""
        com_cfg = self._cfg("Com")
        if com_cfg is None:
            return False
        grp = next(
            (c for c in _iter_containers_by_def(com_cfg, "ComSignalGroup") if c.short_name == group_name),
            None,
        )
        if grp is None:
            return False
        sig_c = next(
            (c for c in _iter_containers_by_def(com_cfg, "ComSignal") if c.short_name == signal_name),
            None,
        )
        sig_path = (
            self._container_ref_path("Com", sig_c).strip().rstrip("/")
            if sig_c is not None
            else ""
        )

        def _matches(ref_obj: EcucReferenceValue) -> bool:
            raw = (ref_obj.value_ref or "").strip().rstrip("/")
            if not raw:
                return False
            if sig_path and raw == sig_path:
                return True
            return _ar_leaf(raw) == signal_name

        has_match = any(_matches(r) for r in _get_all_refs(grp, "ComSignalRefs"))
        if not has_match:
            return False

        self._check_editable("Com", grp, "ComSignalRefs")
        # Convert a single reference into multi before removal when needed.
        if "ComSignalRefs" in grp.reference_values and "ComSignalRefs" not in grp.multi_reference_values:
            single = grp.reference_values.pop("ComSignalRefs")
            single.index = 0
            grp.multi_reference_values["ComSignalRefs"] = [single]
        elif "ComSignalRefs" in grp.reference_values:
            if _matches(grp.reference_values["ComSignalRefs"]):
                del grp.reference_values["ComSignalRefs"]
                self._mark_modified("Com")
                return True
        refs = grp.multi_reference_values.get("ComSignalRefs", [])
        for idx, r in enumerate(refs):
            if _matches(r):
                del refs[idx]
                self._mark_modified("Com")
                return True
        return False

    def delete_signal_group(self, group_name: str) -> bool:
        """Remove a ``ComSignalGroup`` container entirely (returns True if removed)."""
        com_cfg = self._cfg("Com")
        if com_cfg is None:
            return False
        config = next(iter(_iter_containers_by_def(com_cfg, "ComConfig")), None)
        if config is None:
            return False
        grp = next(
            (c for c in _iter_containers_by_def(com_cfg, "ComSignalGroup") if c.short_name == group_name),
            None,
        )
        if grp is None:
            return False
        parent = grp.parent if getattr(grp, "parent", None) is not None else config
        self._check_editable("Com", parent, None)
        if getattr(grp, "parent", None) is not None:
            grp.parent.remove_sub_container(grp)
        else:
            parent.remove_sub_container(grp)
        self._mark_modified("Com")
        return True

    def set_signal_group_e2e(self, group_name: str, e2e_ref: str) -> EcucContainerValue:
        """Bind a ``ComSignalGroup`` to an E2E profile via the module-def-compatible reference."""
        com_cfg = self._cfg("Com")
        if com_cfg is None:
            raise ValueError("当前工程未加载 Com 模块")
        grp = next(
            (c for c in _iter_containers_by_def(com_cfg, "ComSignalGroup") if c.short_name == group_name),
            None,
        )
        if grp is None:
            raise ValueError(f"未找到 ComSignalGroup '{group_name}'")
        ref_name = self._com_e2e_ref_name()
        if not ref_name:
            raise ValueError("当前 Com 模块定义未声明 ComE2EMsgRef / ComSignalGroupE2ERef，无法绑定 E2E")
        self._set_ref("Com", grp, ref_name, e2e_ref, dest_type="ECUC-INSTANCE-REFERENCE-DEF")
        return grp

    def _com_e2e_ref_name(self) -> str:
        """Return the E2E reference short-name present in the Com module def, or ``""``."""
        mgr = self._mgr("Com")
        mdef = getattr(mgr, "module_def", None) if mgr is not None else None
        if mdef is not None:
            stack = list(getattr(mdef, "containers", {}).values())
            while stack:
                cd = stack.pop(0)
                if "ComE2EMsgRef" in getattr(cd, "references", {}):
                    return "ComE2EMsgRef"
                if "ComSignalGroupE2ERef" in getattr(cd, "references", {}):
                    return "ComSignalGroupE2ERef"
                stack[:0] = getattr(cd, "sub_containers", {}).values()
        # Synthetic modules without a def structure: default to the standard AUTOSAR name.
        return "ComE2EMsgRef"

    def plan_signal_group_assignment(
        self, group_name: str, signal_names: Sequence[str], *, ipdu_name: str = ""
    ) -> ComSignalGroupPlan:
        """Preview batch assignment of ``signal_names`` to a ``ComSignalGroup``."""
        com_cfg = self._cfg("Com")
        warnings: List[str] = []
        existing_grp_c = next(
            (c for c in _iter_containers_by_def(com_cfg, "ComSignalGroup") if c.short_name == group_name),
            None,
        )
        existing_group = existing_grp_c is not None
        if existing_grp_c is not None and not ipdu_name:
            ipdu_name = _ref_leaf(existing_grp_c, "ComIPduRef")
        existing_sigs = {
            _ar_leaf(r.value_ref)
            for grp in _iter_containers_by_def(com_cfg, "ComSignalGroup")
            if grp.short_name == group_name
            for r in _get_all_refs(grp, "ComSignalRefs")
        }
        known_sigs = {s.short_name for s in _iter_containers_by_def(com_cfg, "ComSignal")}
        actions: List[str] = []
        for s in signal_names:
            if s not in known_sigs:
                actions.append("skip")
                warnings.append(f"信号 '{s}' 不存在，跳过")
            elif s in existing_sigs:
                actions.append("skip")
            else:
                actions.append("assign")
        return ComSignalGroupPlan(
            group_name=group_name,
            ipdu_name=ipdu_name,
            member_signals=list(signal_names),
            actions=actions,
            existing_group=existing_group,
            warnings=warnings,
        )

    def apply_signal_group_assignment(self, plan: ComSignalGroupPlan) -> ComSignalGroupResult:
        """Create the group (if needed) and assign all ``assign``-action members."""
        result = ComSignalGroupResult()
        com_cfg = self._cfg("Com")
        if com_cfg is None:
            result.warnings.append("Com 模块未加载，跳过信号组派生")
            return result
        try:
            grp = self.create_signal_group(plan.group_name, ipdu_name=plan.ipdu_name)
            result.created_group = not plan.existing_group
        except PreLockedError as exc:
            result.skipped_locked.append(str(exc))
            return result
        for sig_name, action in zip(plan.member_signals, plan.actions):
            if action != "assign":
                continue
            try:
                self.assign_signal_to_group(grp.short_name, sig_name)
                result.assigned_signals += 1
            except PreLockedError as exc:
                result.skipped_locked.append(str(exc))
        return result

    # ------------------------------------------------------------------
    # Tab 4: PduR Routing Matrix
    # ------------------------------------------------------------------

    def list_pdur_routing_rows(self) -> List[PduRRoutingRow]:
        """List all PduRRoutingPath entries with source/destination module & PDU status."""
        pdur_cfg = self._cfg("PduR")
        if pdur_cfg is None:
            return []
        ecuc_pdus = self._index_ecuc_pdus()
        bsw_mod_by_name: Dict[str, str] = {}
        for mod_c in _iter_containers_by_def(pdur_cfg, "PduRBswModules"):
            target_leaf = _ref_leaf(mod_c, "PduRBswModuleRef") or mod_c.short_name
            bsw_mod_by_name[mod_c.short_name] = target_leaf

        # Map CanIf CAN IDs by lower PDU leaf for quick cross-reference
        can_id_by_pdu: Dict[str, str] = {}
        for c in _iter_containers_by_def(self._cfg("CanIf"), "CanIfTxPduCfg"):
            leaf = _ref_leaf(c, "CanIfTxPduRef")
            cid = _param_int(c, "CanIfTxPduCanId")
            cid_t = _param_str(c, "CanIfTxPduCanIdType", "STANDARD_CAN")
            if leaf and cid is not None:
                can_id_by_pdu[leaf] = f"0x{cid:08X}" if "EXTENDED" in cid_t else f"0x{cid:03X}"
        for c in _iter_containers_by_def(self._cfg("CanIf"), "CanIfRxPduCfg"):
            leaf = _ref_leaf(c, "CanIfRxPduRef")
            cid = _param_int(c, "CanIfRxPduCanId")
            cid_t = _param_str(c, "CanIfRxPduCanIdType", "STANDARD_CAN")
            if leaf and cid is not None:
                can_id_by_pdu[leaf] = f"0x{cid:08X}" if "EXTENDED" in cid_t else f"0x{cid:03X}"

        # Propagate CanIf CAN IDs through CanTp NSdu <-> NPdu links so TP routes show CAN IDs
        cantp_cfg = self._cfg("CanTp")
        if cantp_cfg is not None:
            for nsdu_def, nsdu_ref_name, npdu_cont_def, npdu_ref_name in (
                ("CanTpRxNSdu", "CanTpRxNSduRef", "CanTpRxNPdu", "CanTpRxNPduRef"),
                ("CanTpTxNSdu", "CanTpTxNSduRef", "CanTpTxNPdu", "CanTpTxNPduRef"),
            ):
                for nsdu in _iter_containers_by_def(cantp_cfg, nsdu_def):
                    nsdu_leaf = _ref_leaf(nsdu, nsdu_ref_name)
                    if not nsdu_leaf or nsdu_leaf in can_id_by_pdu:
                        continue
                    for sub in getattr(nsdu, "sub_containers", []) or []:
                        if _ar_leaf(getattr(sub, "definition_ref", None)) == npdu_cont_def:
                            npdu_leaf = _ref_leaf(sub, npdu_ref_name)
                            if npdu_leaf and npdu_leaf in can_id_by_pdu:
                                can_id_by_pdu[nsdu_leaf] = can_id_by_pdu[npdu_leaf]
                                break

        keyed_rows: List[Tuple[str, str, int, PduRRoutingRow]] = []
        for path_c in _iter_containers_by_def(pdur_cfg, "PduRRoutingPath"):
            comm_type = _param_str(path_c, "PduRRoutingPathCommunicationType", "COMMUNICATION_INTERFACE")
            src_c = None
            dest_list: List[EcucContainerValue] = []
            for sub in getattr(path_c, "sub_containers", []) or []:
                leaf = _ar_leaf(getattr(sub, "definition_ref", None))
                if leaf == "PduRSrcPdu" and src_c is None:
                    src_c = sub
                elif leaf == "PduRDestPdu":
                    dest_list.append(sub)

            src_mod_raw = _ref_leaf(src_c, "PduRSrcPduPduRBswModulesRef")
            src_mod = bsw_mod_by_name.get(src_mod_raw, src_mod_raw)
            src_pdu = _ref_leaf(src_c, "PduRSrcPduRef")
            src_hid = _param_int(src_c, "PduRSourcePduHandleId")
            src_dir = _param_str(src_c, "PduRSrcPduDirection", "")
            src_broken = bool((not src_pdu) or (self._cfg("EcuC") is not None and src_pdu not in ecuc_pdus))
            src_hex = can_id_by_pdu.get(src_pdu, "")
            path_c_path = _container_path("PduR", path_c)

            first_dest_dir = next(
                (_param_str(d, "PduRDestPduDirection", "") for d in dest_list if _param_str(d, "PduRDestPduDirection", "")),
                "",
            )
            first_dest_mod = ""
            if dest_list:
                fdm_raw = _ref_leaf(dest_list[0], "PduRDestPduPduRBswModulesRef")
                first_dest_mod = bsw_mod_by_name.get(fdm_raw, fdm_raw)
            path_sort_dir = src_dir or first_dest_dir
            if not path_sort_dir and (src_mod or first_dest_mod):
                path_sort_dir = self.infer_pdur_direction(src_mod, first_dest_mod)

            if not dest_list:
                keyed_rows.append(
                    (
                        path_sort_dir,
                        path_c.short_name,
                        0,
                        PduRRoutingRow(
                            path_name=path_c.short_name,
                            comm_type=comm_type,
                            direction=src_dir,
                            src_module=src_mod,
                            src_pdu_name=src_pdu,
                            src_handle_id=src_hid,
                            dest_module="",
                            dest_pdu_name="",
                            dest_handle_id=None,
                            can_id_hex=src_hex or "-",
                            has_broken_ref=True,
                            container_path=path_c_path,
                            dest_container_name="",
                            dest_container_path="",
                            dest_index=0,
                            dest_count=0,
                            has_broken_src=src_broken,
                            has_broken_dest=True,
                        ),
                    )
                )
                continue

            dest_count = len(dest_list)
            for d_idx, dest_c in enumerate(dest_list, start=1):
                dest_mod_raw = _ref_leaf(dest_c, "PduRDestPduPduRBswModulesRef")
                dest_mod = bsw_mod_by_name.get(dest_mod_raw, dest_mod_raw)
                dest_pdu = _ref_leaf(dest_c, "PduRDestPduRef")
                dest_dir = _param_str(dest_c, "PduRDestPduDirection", "")
                direction = dest_dir or src_dir
                if not direction and (src_mod or dest_mod):
                    direction = self.infer_pdur_direction(src_mod, dest_mod)
                dest_broken = bool((not dest_pdu) or (self._cfg("EcuC") is not None and dest_pdu not in ecuc_pdus))
                dest_hex = can_id_by_pdu.get(dest_pdu, "")
                if src_hex and dest_hex and src_hex != dest_hex:
                    can_hex = f"{src_hex} → {dest_hex}"
                else:
                    can_hex = src_hex or dest_hex or "-"

                keyed_rows.append(
                    (
                        path_sort_dir,
                        path_c.short_name,
                        d_idx,
                        PduRRoutingRow(
                            path_name=path_c.short_name,
                            comm_type=comm_type,
                            direction=direction,
                            src_module=src_mod,
                            src_pdu_name=src_pdu,
                            src_handle_id=src_hid,
                            dest_module=dest_mod,
                            dest_pdu_name=dest_pdu,
                            dest_handle_id=_param_int(dest_c, "PduRDestPduHandleId"),
                            can_id_hex=can_hex,
                            has_broken_ref=(src_broken or dest_broken),
                            container_path=path_c_path,
                            dest_container_name=dest_c.short_name,
                            dest_container_path=_container_path("PduR", dest_c),
                            dest_index=d_idx,
                            dest_count=dest_count,
                            has_broken_src=src_broken,
                            has_broken_dest=dest_broken,
                        ),
                    )
                )
        keyed_rows.sort(key=lambda item: (item[0], item[1], item[2]))
        return [item[3] for item in keyed_rows]

    # ------------------------------------------------------------------
    # Interactive Edits & HandleId Recompute
    # ------------------------------------------------------------------

    @staticmethod
    def infer_pdur_direction(src_module: str, dest_module: str) -> str:
        """Infer PduR routing direction ('TRANSMIT' or 'RECEIVE') from source and destination modules."""
        lower_mods = {"canif", "cantp", "linif", "lintp", "frif", "frtp", "soad", "doip", "ethif"}
        upper_mods = {"com", "dcm", "ipdum", "ldcom", "j1939dcm", "j1939rm", "nm", "cannm"}
        src_l = (src_module or "").strip().lower()
        dest_l = (dest_module or "").strip().lower()

        src_is_upper = src_l in upper_mods
        dest_is_upper = dest_l in upper_mods
        src_is_lower = src_l in lower_mods or (bool(src_l) and not src_is_upper and (src_l.endswith("if") or src_l.endswith("tp")))
        dest_is_lower = dest_l in lower_mods or (bool(dest_l) and not dest_is_upper and (dest_l.endswith("if") or dest_l.endswith("tp")))

        if src_is_lower and dest_is_upper:
            return "RECEIVE"
        if src_is_upper and dest_is_lower:
            return "TRANSMIT"
        if src_is_lower and not dest_is_lower:
            return "RECEIVE"
        if dest_is_lower and not src_is_lower:
            return "TRANSMIT"
        if src_is_upper:
            return "TRANSMIT"
        if dest_is_upper:
            return "RECEIVE"
        return "TRANSMIT"

    def update_message_properties(
        self,
        canif_pdu_name: Optional[str],
        com_ipdu_name: Optional[str],
        *,
        can_id: Optional[int] = None,
        can_id_type: Optional[str] = None,
        dlc: Optional[int] = None,
        tx_mode: Optional[str] = None,
        cycle_time_ms: Optional[float] = None,
    ) -> None:
        """Update CAN ID/type/DLC (synced with linked EcuC PDUs) and ComTxMode/period."""
        canif_c: Optional[EcucContainerValue] = None
        is_tx_canif = True
        if canif_pdu_name:
            for c in _iter_containers_by_def(self._cfg("CanIf"), "CanIfTxPduCfg"):
                if c.short_name == canif_pdu_name:
                    canif_c = c
                    is_tx_canif = True
                    break
            if canif_c is None:
                for c in _iter_containers_by_def(self._cfg("CanIf"), "CanIfRxPduCfg"):
                    if c.short_name == canif_pdu_name:
                        canif_c = c
                        is_tx_canif = False
                        break

        com_c: Optional[EcucContainerValue] = None
        if com_ipdu_name:
            for c in _iter_containers_by_def(self._cfg("Com"), "ComIPdu"):
                if c.short_name == com_ipdu_name:
                    com_c = c
                    break

        # Validate all inputs atomically before applying any mutations
        parsed_id: Optional[int] = None
        eff_id_type_str: Optional[str] = None
        if canif_c is not None:
            existing_id_type = _param_str(
                canif_c,
                "CanIfTxPduCanIdType" if is_tx_canif else "CanIfRxPduCanIdType",
                "STANDARD_CAN",
            )
            eff_id_type = can_id_type.strip() if can_id_type is not None else existing_id_type
            if can_id_type is not None:
                if eff_id_type not in CAN_ID_TYPES:
                    raise ValueError(f"不支持的帧类型: {can_id_type!r}")
                eff_id_type_str = eff_id_type

            is_extended = "EXTENDED" in eff_id_type.upper()
            is_fd = "FD" in eff_id_type.upper()

            if can_id is not None:
                if isinstance(can_id, bool):
                    raise ValueError(f"无效的 CAN ID: {can_id!r}")
                parsed_id = can_id if isinstance(can_id, int) else _parse_int(can_id)
                if parsed_id is None:
                    raise ValueError(f"无效的 CAN ID: {can_id!r}")

            max_id = 0x1FFFFFFF if is_extended else 0x7FF
            check_id = (
                parsed_id
                if parsed_id is not None
                else _param_int(canif_c, "CanIfTxPduCanId" if is_tx_canif else "CanIfRxPduCanId")
            )
            if check_id is not None and (check_id < 0 or check_id > max_id):
                kind_label = "扩展帧" if is_extended else "标准帧"
                raise ValueError(f"{kind_label} CAN ID 超出有效范围 (0x0..0x{max_id:X}): 0x{check_id:X}")

            max_dlc = 64 if is_fd else 8
        else:
            max_dlc = 64

        parsed_dlc: Optional[int] = None
        if dlc is not None:
            if isinstance(dlc, bool):
                raise ValueError(f"无效的 DLC: {dlc!r}")
            try:
                parsed_dlc = int(dlc)
            except (TypeError, ValueError) as exc:
                raise ValueError(f"无效的 DLC: {dlc!r}") from exc
            if parsed_dlc < 0 or parsed_dlc > max_dlc:
                type_hint = eff_id_type if canif_c is not None else "CAN"
                raise ValueError(f"{type_hint} DLC 超出有效范围 (0..{max_dlc}): {parsed_dlc}")
        elif canif_c is not None and can_id_type is not None:
            existing_dlc = _param_int(canif_c, "CanIfTxPduDlc" if is_tx_canif else "CanIfRxPduDlc")
            if existing_dlc is not None and (existing_dlc < 0 or existing_dlc > max_dlc):
                raise ValueError(
                    f"{eff_id_type} 当前 DLC={existing_dlc} 超出有效范围 (0..{max_dlc})，请同步修改 DLC"
                )

        tx_mode_norm: Optional[str] = None
        if tx_mode is not None:
            tx_mode_norm = tx_mode.strip()
            if tx_mode_norm not in COM_TX_MODES:
                raise ValueError(f"不支持的发送模式: {tx_mode!r}")

        parsed_cycle_ms: Optional[float] = None
        if cycle_time_ms is not None:
            if isinstance(cycle_time_ms, bool):
                raise ValueError(f"无效的周期值: {cycle_time_ms!r}")
            try:
                parsed_cycle_ms = float(cycle_time_ms)
            except (TypeError, ValueError) as exc:
                raise ValueError(f"无效的周期值: {cycle_time_ms!r}") from exc
            if parsed_cycle_ms < 0:
                raise ValueError(f"发送周期 (ms) 不能为负数: {parsed_cycle_ms}")

        # Apply validated updates
        if canif_c is not None:
            if parsed_id is not None:
                pname = "CanIfTxPduCanId" if is_tx_canif else "CanIfRxPduCanId"
                self._set_param("CanIf", canif_c, pname, parsed_id, "ECUC-INTEGER-PARAM-DEF")
            if eff_id_type_str is not None:
                pname = "CanIfTxPduCanIdType" if is_tx_canif else "CanIfRxPduCanIdType"
                self._set_param("CanIf", canif_c, pname, eff_id_type_str, "ECUC-ENUMERATION-PARAM-DEF")
            if parsed_dlc is not None:
                pname = "CanIfTxPduDlc" if is_tx_canif else "CanIfRxPduDlc"
                self._set_param("CanIf", canif_c, pname, parsed_dlc, "ECUC-INTEGER-PARAM-DEF")

        if parsed_dlc is not None:
            ecuc_pdus = self._index_ecuc_pdus()
            linked_leaves: Set[str] = set()
            if canif_c is not None:
                lower = _ref_leaf(canif_c, "CanIfTxPduRef" if is_tx_canif else "CanIfRxPduRef")
                if lower:
                    linked_leaves.add(lower)
            if com_c is not None:
                upper = _ref_leaf(com_c, "ComPduIdRef")
                if upper:
                    linked_leaves.add(upper)
            for leaf in linked_leaves:
                epdu = ecuc_pdus.get(leaf)
                if epdu is not None:
                    self._set_param("EcuC", epdu, "PduLength", parsed_dlc, "ECUC-INTEGER-PARAM-DEF")

        if com_c is not None and (tx_mode_norm is not None or parsed_cycle_ms is not None):
            self._apply_com_tx_timing(com_c, tx_mode=tx_mode_norm, cycle_time_ms=parsed_cycle_ms)

    def _apply_com_tx_timing(
        self,
        com_c: EcucContainerValue,
        *,
        tx_mode: Optional[str] = None,
        cycle_time_ms: Optional[float] = None,
    ) -> None:
        if tx_mode is None and cycle_time_ms is None:
            return
        base_com = self._module_base_def("Com")
        tx_ipdu = next(
            (s for s in getattr(com_c, "sub_containers", []) or [] if _ar_leaf(getattr(s, "definition_ref", None)) == "ComTxIPdu"),
            None,
        )
        if tx_ipdu is None:
            self._check_editable("Com", com_c, None)
            tx_ipdu = EcucContainerValue(
                short_name="ComTxIPdu",
                definition_ref=f"{base_com}/ComConfig/ComIPdu/ComTxIPdu",
                def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
            )
            com_c.add_sub_container(tx_ipdu)
            self._mark_modified("Com")

        tm_true = next(
            (s for s in getattr(tx_ipdu, "sub_containers", []) or [] if _ar_leaf(getattr(s, "definition_ref", None)) == "ComTxModeTrue"),
            None,
        )
        if tm_true is None:
            self._check_editable("Com", tx_ipdu, None)
            tm_true = EcucContainerValue(
                short_name="ComTxModeTrue",
                definition_ref=f"{base_com}/ComConfig/ComIPdu/ComTxIPdu/ComTxModeTrue",
                def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
            )
            tx_ipdu.add_sub_container(tm_true)
            self._mark_modified("Com")

        tm = next(
            (s for s in getattr(tm_true, "sub_containers", []) or [] if _ar_leaf(getattr(s, "definition_ref", None)) == "ComTxMode"),
            None,
        )
        if tm is None:
            self._check_editable("Com", tm_true, None)
            tm = EcucContainerValue(
                short_name="ComTxMode",
                definition_ref=f"{base_com}/ComConfig/ComIPdu/ComTxIPdu/ComTxModeTrue/ComTxMode",
                def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
            )
            tm_true.add_sub_container(tm)
            self._mark_modified("Com")

        if tx_mode is not None:
            self._set_param("Com", tm, "ComTxModeMode", tx_mode.strip(), "ECUC-ENUMERATION-PARAM-DEF")
        if cycle_time_ms is not None:
            self._set_param(
                "Com",
                tm,
                "ComTxModeTimePeriod",
                round(float(cycle_time_ms) / 1000.0, 6),
                "ECUC-FLOAT-PARAM-DEF",
            )

    def update_signal_properties(
        self,
        signal_name: str,
        *,
        bit_position: Optional[int] = None,
        bit_size: Optional[int] = None,
        endianness: Optional[str] = None,
        signal_type: Optional[str] = None,
        init_value: Optional[str] = None,
        transfer_property: Optional[str] = None,
        timeout_sec: Optional[float] = None,
    ) -> EcucContainerValue:
        """Update layout, type, init value, transfer property, or timeout on a ComSignal."""
        sig = next(
            (c for c in _iter_containers_by_def(self._cfg("Com"), "ComSignal") if c.short_name == signal_name),
            None,
        )
        if sig is None:
            raise ValueError(f"未找到 ComSignal '{signal_name}'")
        if bit_position is not None:
            self._set_param("Com", sig, "ComBitPosition", int(bit_position), "ECUC-INTEGER-PARAM-DEF")
        if bit_size is not None:
            self._set_param("Com", sig, "ComBitSize", int(bit_size), "ECUC-INTEGER-PARAM-DEF")
        if endianness is not None:
            self._set_param("Com", sig, "ComSignalEndianness", endianness.strip(), "ECUC-ENUMERATION-PARAM-DEF")
        if signal_type is not None:
            self._set_param("Com", sig, "ComSignalType", signal_type.strip(), "ECUC-ENUMERATION-PARAM-DEF")
        if init_value is not None:
            self._set_param("Com", sig, "ComSignalInitValue", str(init_value).strip(), "ECUC-STRING-PARAM-DEF")
        if transfer_property is not None:
            self._set_param("Com", sig, "ComTransferProperty", transfer_property.strip(), "ECUC-ENUMERATION-PARAM-DEF")
        if timeout_sec is not None:
            if timeout_sec <= 0:
                if "ComTimeout" in sig.parameter_values:
                    self._check_editable("Com", sig, "ComTimeout")
                    sig.remove_parameter_value("ComTimeout")
                    self._mark_modified("Com")
            else:
                self._set_param("Com", sig, "ComTimeout", float(timeout_sec), "ECUC-FLOAT-PARAM-DEF")
        return sig

    def _find_or_create_pdur_table(self) -> Tuple[EcucContainerValue, EcucContainerValue]:
        pdur_cfg = self._cfg("PduR")
        if pdur_cfg is None:
            raise ValueError("当前工程未加载 PduR 模块")
        base = self._module_base_def("PduR")
        tables = next(
            (_iter_containers_by_def(pdur_cfg, "PduRRoutingTables").__iter__()),
            None,
        )
        if tables is None:
            self._check_editable("PduR", pdur_cfg, None)
            tables = EcucContainerValue(
                short_name="PduRRoutingTables",
                definition_ref=f"{base}/PduRRoutingTables",
                def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
            )
            pdur_cfg.add_container(tables)
            self._mark_modified("PduR")
        table = next(
            (s for s in getattr(tables, "sub_containers", []) or [] if _ar_leaf(getattr(s, "definition_ref", None)) == "PduRRoutingTable"),
            None,
        )
        if table is None:
            self._check_editable("PduR", tables, None)
            table = EcucContainerValue(
                short_name="PduRRoutingTable",
                definition_ref=f"{base}/PduRRoutingTables/PduRRoutingTable",
                def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
            )
            tables.add_sub_container(table)
            self._mark_modified("PduR")
        return tables, table

    def _pdur_bsw_module_ref_path(self, mod_name: str) -> Optional[str]:
        pdur_cfg = self._cfg("PduR")
        if pdur_cfg is None or not mod_name:
            return None
        for mod_c in _iter_containers_by_def(pdur_cfg, "PduRBswModules"):
            target = _ref_leaf(mod_c, "PduRBswModuleRef") or mod_c.short_name
            if mod_c.short_name == mod_name or target == mod_name:
                return self._container_ref_path("PduR", mod_c)
        return None

    def _next_pdur_dest_handle_id(self, eff_direction: str, comm_type: str) -> int:
        comm_tag = "TP" if "TRANSPORT" in (comm_type or "").upper() else "IF"
        _, _, dest_groups = self._group_pdur_handle_containers(self._cfg("PduR"))
        used_dest_hids: Set[int] = set()
        for c in dest_groups.get((eff_direction, comm_tag), []):
            hid = _param_int(c, "PduRDestPduHandleId")
            if hid is not None:
                used_dest_hids.add(hid)
        return (max(used_dest_hids) + 1) if used_dest_hids else 0

    @staticmethod
    def _unique_dest_short_name(path_c: EcucContainerValue, base_name: str) -> str:
        existing = {s.short_name for s in getattr(path_c, "sub_containers", []) or []}
        if base_name not in existing:
            return base_name
        idx = 2
        while f"{base_name}_{idx}" in existing:
            idx += 1
        return f"{base_name}_{idx}"

    def _attach_pdur_dest_pdu(
        self,
        path_c: EcucContainerValue,
        dest_short_name: str,
        dest_module: str,
        dest_pdu_leaf: str,
        eff_direction: str,
        dest_hid: int,
    ) -> EcucContainerValue:
        base = self._module_base_def("PduR")
        dest_c = EcucContainerValue(
            short_name=dest_short_name,
            definition_ref=f"{base}/PduRRoutingTables/PduRRoutingTable/PduRRoutingPath/PduRDestPdu",
            def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        path_c.add_sub_container(dest_c)
        try:
            self._set_param("PduR", dest_c, "PduRDestPduHandleId", dest_hid, "ECUC-INTEGER-PARAM-DEF")
            self._set_param("PduR", dest_c, "PduRDestPduDirection", eff_direction, "ECUC-ENUMERATION-PARAM-DEF")
            self._set_ref("PduR", dest_c, "PduRDestPduRef", self._ref_prefix("EcuC", f"EcucPduCollection/{dest_pdu_leaf}"))
            dest_mod_ref = self._pdur_bsw_module_ref_path(dest_module)
            if dest_mod_ref:
                self._set_ref("PduR", dest_c, "PduRDestPduPduRBswModulesRef", dest_mod_ref)
        except PreLockedError:
            path_c.remove_sub_container(dest_c)
            raise
        return dest_c

    def add_pdur_routing_path(
        self,
        path_name: str,
        src_module: str,
        src_pdu_leaf: str,
        dest_module: str,
        dest_pdu_leaf: str,
        *,
        comm_type: str = "COMMUNICATION_INTERFACE",
        direction: Optional[str] = None,
        extra_destinations: Optional[Sequence[Tuple[Any, ...]]] = None,
    ) -> EcucContainerValue:
        """Create a new PduRRoutingPath container with PduRSrcPdu and one or more PduRDestPdu."""
        path_name = (path_name or "").strip()
        src_pdu_leaf = (src_pdu_leaf or "").strip()
        dest_pdu_leaf = (dest_pdu_leaf or "").strip()
        src_module = (src_module or "").strip()
        dest_module = (dest_module or "").strip()
        if not path_name or not src_pdu_leaf or not dest_pdu_leaf:
            raise ValueError("路径名、源 EcuC PDU 和目的 EcuC PDU 均不能为空")

        eff_direction = (direction or "").strip().upper() or self.infer_pdur_direction(src_module, dest_module)
        if eff_direction not in ("TRANSMIT", "RECEIVE"):
            raise ValueError(f"不支持的 PduR 路由方向: {eff_direction!r}")

        parsed_extras: List[Tuple[str, str, str]] = []
        if extra_destinations:
            for item in extra_destinations:
                if len(item) == 2:
                    d_mod_raw, d_pdu_raw = item
                    d_dir_raw = None
                elif len(item) == 3:
                    d_mod_raw, d_pdu_raw, d_dir_raw = item
                else:
                    raise ValueError(f"无效的附加目的条目: {item!r}")
                d_mod = str(d_mod_raw or "").strip()
                d_pdu = str(d_pdu_raw or "").strip()
                if not d_pdu:
                    raise ValueError("附加目的 EcuC PDU 不能为空")
                d_dir = (
                    str(d_dir_raw).strip().upper()
                    if d_dir_raw is not None and str(d_dir_raw).strip()
                    else (self.infer_pdur_direction(src_module, d_mod) if (src_module or d_mod) else eff_direction)
                )
                if d_dir not in ("TRANSMIT", "RECEIVE"):
                    raise ValueError(f"不支持的 PduR 目的方向: {d_dir!r}")
                parsed_extras.append((d_mod, d_pdu, d_dir))

        tables, table = self._find_or_create_pdur_table()
        for existing in _iter_containers_by_def(self._cfg("PduR"), "PduRRoutingPath"):
            if existing.short_name == path_name:
                raise ValueError(f"PduRRoutingPath '{path_name}' 已存在")

        comm_tag = "TP" if "TRANSPORT" in comm_type.upper() else "IF"
        src_check_groups, src_recompute_groups, dest_groups = self._group_pdur_handle_containers(self._cfg("PduR"))
        src_recomp_key = ("TRANSMIT", "ALL") if eff_direction == "TRANSMIT" else (eff_direction, comm_tag)
        used_src_hids: Set[int] = set()
        for c in src_recompute_groups.get(src_recomp_key, []) + src_check_groups.get((eff_direction, comm_tag), []):
            hid = _param_int(c, "PduRSourcePduHandleId")
            if hid is not None:
                used_src_hids.add(hid)
        next_src_hid = (max(used_src_hids) + 1) if used_src_hids else 0

        next_dest_by_dir: Dict[str, int] = {}

        def _alloc_dest_hid(d_dir: str) -> int:
            if d_dir not in next_dest_by_dir:
                used_hids: Set[int] = set()
                for c in dest_groups.get((d_dir, comm_tag), []):
                    hid = _param_int(c, "PduRDestPduHandleId")
                    if hid is not None:
                        used_hids.add(hid)
                next_dest_by_dir[d_dir] = (max(used_hids) + 1) if used_hids else 0
            val = next_dest_by_dir[d_dir]
            next_dest_by_dir[d_dir] = val + 1
            return val

        base = self._module_base_def("PduR")
        self._check_editable("PduR", table, None)
        path_c = EcucContainerValue(
            short_name=path_name,
            definition_ref=f"{base}/PduRRoutingTables/PduRRoutingTable/PduRRoutingPath",
            def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
        )
        table.add_sub_container(path_c)
        try:
            self._set_param("PduR", path_c, "PduRRoutingPathCommunicationType", comm_type, "ECUC-ENUMERATION-PARAM-DEF")
            lock_c = next((s for s in getattr(tables, "sub_containers", []) or [] if _ar_leaf(getattr(s, "definition_ref", None)) == "PduRLock"), None)
            if lock_c is not None:
                self._set_ref("PduR", path_c, "PduRLockRef", self._container_ref_path("PduR", lock_c))

            src_c = EcucContainerValue(
                short_name=f"PduRSrc_{src_pdu_leaf}",
                definition_ref=f"{base}/PduRRoutingTables/PduRRoutingTable/PduRRoutingPath/PduRSrcPdu",
                def_dest_type="ECUC-PARAM-CONF-CONTAINER-DEF",
            )
            path_c.add_sub_container(src_c)
            self._set_param("PduR", src_c, "PduRSourcePduHandleId", next_src_hid, "ECUC-INTEGER-PARAM-DEF")
            self._set_param("PduR", src_c, "PduRSrcPduDirection", eff_direction, "ECUC-ENUMERATION-PARAM-DEF")
            self._set_ref("PduR", src_c, "PduRSrcPduRef", self._ref_prefix("EcuC", f"EcucPduCollection/{src_pdu_leaf}"))
            src_mod_ref = self._pdur_bsw_module_ref_path(src_module)
            if src_mod_ref:
                self._set_ref("PduR", src_c, "PduRSrcPduPduRBswModulesRef", src_mod_ref)

            self._attach_pdur_dest_pdu(
                path_c,
                self._unique_dest_short_name(path_c, dest_pdu_leaf),
                dest_module,
                dest_pdu_leaf,
                eff_direction,
                _alloc_dest_hid(eff_direction),
            )
            for ex_mod, ex_pdu, ex_dir in parsed_extras:
                self._attach_pdur_dest_pdu(
                    path_c,
                    self._unique_dest_short_name(path_c, ex_pdu),
                    ex_mod,
                    ex_pdu,
                    ex_dir,
                    _alloc_dest_hid(ex_dir),
                )
        except PreLockedError:
            table.remove_sub_container(path_c)
            raise

        self._mark_modified("PduR")
        self._refresh_project_references()
        return path_c

    def add_pdur_dest_pdu(
        self,
        path_name: str,
        dest_module: str,
        dest_pdu_leaf: str,
        *,
        direction: Optional[str] = None,
        dest_name: Optional[str] = None,
    ) -> EcucContainerValue:
        """Append an additional PduRDestPdu branch to an existing PduRRoutingPath (1-to-N multicast/gateway)."""
        pdur_cfg = self._cfg("PduR")
        if pdur_cfg is None:
            raise ValueError("当前工程未加载 PduR 模块")
        path_c = next(
            (c for c in _iter_containers_by_def(pdur_cfg, "PduRRoutingPath") if c.short_name == path_name),
            None,
        )
        if path_c is None:
            raise ValueError(f"未找到 PduRRoutingPath '{path_name}'")
        dest_pdu_leaf = (dest_pdu_leaf or "").strip()
        dest_module = (dest_module or "").strip()
        if not dest_pdu_leaf:
            raise ValueError("目的 EcuC PDU 不能为空")

        src_c = next(
            (s for s in getattr(path_c, "sub_containers", []) or [] if _ar_leaf(getattr(s, "definition_ref", None)) == "PduRSrcPdu"),
            None,
        )
        src_mod = _ref_leaf(src_c, "PduRSrcPduPduRBswModulesRef")
        src_mod_resolved = src_mod
        for mod_c in _iter_containers_by_def(pdur_cfg, "PduRBswModules"):
            if mod_c.short_name == src_mod:
                src_mod_resolved = _ref_leaf(mod_c, "PduRBswModuleRef") or src_mod
                break
        src_dir = _param_str(src_c, "PduRSrcPduDirection", "").upper()

        if direction is not None and direction.strip():
            eff_direction = direction.strip().upper()
            if eff_direction not in ("TRANSMIT", "RECEIVE"):
                raise ValueError(f"不支持的 PduR 路由方向: {direction!r}")
        elif src_mod_resolved or dest_module:
            eff_direction = self.infer_pdur_direction(src_mod_resolved, dest_module)
        else:
            eff_direction = src_dir or "TRANSMIT"

        comm_type = _param_str(path_c, "PduRRoutingPathCommunicationType", "COMMUNICATION_INTERFACE")
        next_dest_hid = self._next_pdur_dest_handle_id(eff_direction, comm_type)

        if dest_name is not None and dest_name.strip():
            dest_short_name = dest_name.strip()
            existing_names = {s.short_name for s in getattr(path_c, "sub_containers", []) or []}
            if dest_short_name in existing_names:
                raise ValueError(f"路径 '{path_name}' 下已存在目的容器 '{dest_short_name}'")
        else:
            dest_short_name = self._unique_dest_short_name(path_c, dest_pdu_leaf)

        self._check_editable("PduR", path_c, None)
        dest_c = self._attach_pdur_dest_pdu(
            path_c, dest_short_name, dest_module, dest_pdu_leaf, eff_direction, next_dest_hid
        )
        self._mark_modified("PduR")
        self._refresh_project_references()
        return dest_c

    def update_pdur_routing_path(
        self,
        path_name: str,
        *,
        src_module: Optional[str] = None,
        src_pdu_leaf: Optional[str] = None,
        dest_module: Optional[str] = None,
        dest_pdu_leaf: Optional[str] = None,
        comm_type: Optional[str] = None,
        direction: Optional[str] = None,
        dest_name: Optional[str] = None,
        dest_direction: Optional[str] = None,
    ) -> EcucContainerValue:
        pdur_cfg = self._cfg("PduR")
        path_c = next(
            (c for c in _iter_containers_by_def(pdur_cfg, "PduRRoutingPath") if c.short_name == path_name),
            None,
        )
        if path_c is None:
            raise ValueError(f"未找到 PduRRoutingPath '{path_name}'")
        eff_dir: Optional[str] = None
        if direction is not None:
            eff_dir = direction.strip().upper()
            if eff_dir not in ("TRANSMIT", "RECEIVE"):
                raise ValueError(f"不支持的 PduR 路由方向: {direction!r}")
        eff_dest_direction: Optional[str] = None
        if dest_direction is not None:
            eff_dest_direction = dest_direction.strip().upper()
            if eff_dest_direction not in ("TRANSMIT", "RECEIVE"):
                raise ValueError(f"不支持的 PduR 目的方向: {dest_direction!r}")
        if src_pdu_leaf is not None and not src_pdu_leaf.strip():
            raise ValueError("源 EcuC PDU 不能为空")
        if dest_pdu_leaf is not None and not dest_pdu_leaf.strip():
            raise ValueError("目的 EcuC PDU 不能为空")

        src_subs = [
            s for s in getattr(path_c, "sub_containers", []) or []
            if _ar_leaf(getattr(s, "definition_ref", None)) == "PduRSrcPdu"
        ]
        dest_subs = [
            s for s in getattr(path_c, "sub_containers", []) or []
            if _ar_leaf(getattr(s, "definition_ref", None)) == "PduRDestPdu"
        ]
        target_dest: Optional[EcucContainerValue] = None
        if dest_name is not None and dest_name.strip():
            target_dest = next((d for d in dest_subs if d.short_name == dest_name.strip()), None)
            if target_dest is None:
                raise ValueError(f"路径 '{path_name}' 下未找到目的分支 '{dest_name}'")
        elif dest_subs:
            target_dest = dest_subs[0]

        if comm_type is not None:
            self._set_param("PduR", path_c, "PduRRoutingPathCommunicationType", comm_type, "ECUC-ENUMERATION-PARAM-DEF")

        src_c = src_subs[0] if src_subs else None
        if src_c is not None:
            if src_module is not None:
                mref = self._pdur_bsw_module_ref_path(src_module)
                if mref:
                    self._set_ref("PduR", src_c, "PduRSrcPduPduRBswModulesRef", mref)
            if src_pdu_leaf is not None:
                self._set_ref("PduR", src_c, "PduRSrcPduRef", self._ref_prefix("EcuC", f"EcucPduCollection/{src_pdu_leaf.strip()}"))
            if eff_dir is not None:
                self._set_param("PduR", src_c, "PduRSrcPduDirection", eff_dir, "ECUC-ENUMERATION-PARAM-DEF")

        eff_dest_dir = eff_dest_direction if eff_dest_direction is not None else eff_dir
        if target_dest is not None:
            if dest_module is not None:
                mref = self._pdur_bsw_module_ref_path(dest_module)
                if mref:
                    self._set_ref("PduR", target_dest, "PduRDestPduPduRBswModulesRef", mref)
            if dest_pdu_leaf is not None:
                self._set_ref("PduR", target_dest, "PduRDestPduRef", self._ref_prefix("EcuC", f"EcucPduCollection/{dest_pdu_leaf.strip()}"))
            if eff_dest_dir is not None:
                self._set_param("PduR", target_dest, "PduRDestPduDirection", eff_dest_dir, "ECUC-ENUMERATION-PARAM-DEF")
        elif dest_pdu_leaf is not None:
            eff_comm = comm_type or _param_str(path_c, "PduRRoutingPathCommunicationType", "COMMUNICATION_INTERFACE")
            new_dest_dir = eff_dest_dir or _param_str(src_c, "PduRSrcPduDirection", "").upper() or self.infer_pdur_direction(src_module or "", dest_module or "")
            self._check_editable("PduR", path_c, None)
            self._attach_pdur_dest_pdu(
                path_c,
                self._unique_dest_short_name(path_c, dest_pdu_leaf.strip()),
                dest_module or "",
                dest_pdu_leaf.strip(),
                new_dest_dir,
                self._next_pdur_dest_handle_id(new_dest_dir, eff_comm),
            )
        self._refresh_project_references()
        return path_c

    def remove_pdur_dest_pdu(self, path_name: str, dest_name: str) -> bool:
        """Remove a single PduRDestPdu branch from a 1-to-N PduRRoutingPath."""
        pdur_cfg = self._cfg("PduR")
        if pdur_cfg is None:
            return False
        path_c = next(
            (c for c in _iter_containers_by_def(pdur_cfg, "PduRRoutingPath") if c.short_name == path_name),
            None,
        )
        if path_c is None:
            return False
        dest_subs = [
            s for s in getattr(path_c, "sub_containers", []) or []
            if _ar_leaf(getattr(s, "definition_ref", None)) == "PduRDestPdu"
        ]
        target_dest = next((d for d in dest_subs if d.short_name == dest_name), None)
        if target_dest is None:
            return False
        if len(dest_subs) <= 1:
            raise ValueError(f"路径 '{path_name}' 仅剩最后一个目的分支，请使用「删除选中路由」删除整条路径")
        self._check_editable("PduR", target_dest, None)
        path_c.remove_sub_container(target_dest)
        if hasattr(self.project, "unregister_container_references"):
            self.project.unregister_container_references(target_dest)
        self._mark_modified("PduR")
        self._refresh_project_references()
        return True

    def remove_pdur_routing_path(self, path_name: str) -> bool:
        pdur_cfg = self._cfg("PduR")
        if pdur_cfg is None:
            return False
        path_c = next(
            (c for c in _iter_containers_by_def(pdur_cfg, "PduRRoutingPath") if c.short_name == path_name),
            None,
        )
        if path_c is None or getattr(path_c, "parent", None) is None:
            return False
        self._check_editable("PduR", path_c, None)
        path_c.parent.remove_sub_container(path_c)
        if hasattr(self.project, "unregister_container_references"):
            self.project.unregister_container_references(path_c)
        self._mark_modified("PduR")
        self._refresh_project_references()
        return True

    @staticmethod
    def _group_pdur_handle_containers(
        pdur_cfg: Optional[EcucModuleConfiguration],
    ) -> Tuple[
        Dict[Tuple[str, str], List[EcucContainerValue]],
        Dict[Tuple[str, str], List[EcucContainerValue]],
        Dict[Tuple[str, str], List[EcucContainerValue]],
    ]:
        """Group PduRSrcPdu and PduRDestPdu containers by AUTOSAR/MICROSAR HandleId namespace."""
        src_check_groups: Dict[Tuple[str, str], List[EcucContainerValue]] = {}
        src_recompute_groups: Dict[Tuple[str, str], List[EcucContainerValue]] = {}
        dest_groups: Dict[Tuple[str, str], List[EcucContainerValue]] = {}

        for path_c in _iter_containers_by_def(pdur_cfg, "PduRRoutingPath"):
            comm_raw = _param_str(path_c, "PduRRoutingPathCommunicationType", "COMMUNICATION_INTERFACE").upper()
            comm_tag = "TP" if "TRANSPORT" in comm_raw else "IF"
            src_list: List[EcucContainerValue] = []
            dest_list: List[EcucContainerValue] = []
            for sub in getattr(path_c, "sub_containers", []) or []:
                leaf = _ar_leaf(getattr(sub, "definition_ref", None))
                if leaf == "PduRSrcPdu":
                    src_list.append(sub)
                elif leaf == "PduRDestPdu":
                    dest_list.append(sub)

            fallback_dir = ""
            for s in src_list:
                d = _param_str(s, "PduRSrcPduDirection", "").upper()
                if d:
                    fallback_dir = d
                    break
            if not fallback_dir:
                for d_c in dest_list:
                    d = _param_str(d_c, "PduRDestPduDirection", "").upper()
                    if d:
                        fallback_dir = d
                        break
            fallback_dir = fallback_dir or "DEFAULT"

            for s in src_list:
                src_dir = _param_str(s, "PduRSrcPduDirection", "").upper() or fallback_dir
                src_check_groups.setdefault((src_dir, comm_tag), []).append(s)
                recomp_key = ("TRANSMIT", "ALL") if src_dir == "TRANSMIT" else (src_dir, comm_tag)
                src_recompute_groups.setdefault(recomp_key, []).append(s)

            for d_c in dest_list:
                dest_dir = _param_str(d_c, "PduRDestPduDirection", "").upper() or fallback_dir
                dest_groups.setdefault((dest_dir, comm_tag), []).append(d_c)

        return src_check_groups, src_recompute_groups, dest_groups

    def _group_com_handle_containers(
        self, com_cfg: Optional[EcucModuleConfiguration]
    ) -> Tuple[Dict[str, List[EcucContainerValue]], Dict[str, List[EcucContainerValue]]]:
        """Group ComIPdu and ComSignal containers by direction namespace."""
        ipdu_by_dir: Dict[str, List[EcucContainerValue]] = {}
        for ipdu in _iter_containers_by_def(com_cfg, "ComIPdu"):
            d_key = _param_str(ipdu, "ComIPduDirection", "SEND").upper() or "SEND"
            ipdu_by_dir.setdefault(d_key, []).append(ipdu)

        _, _, sig_to_ipdu, ipdu_dir = self._collect_ipdu_signals()
        sig_by_dir: Dict[str, List[EcucContainerValue]] = {}
        for sig in _iter_containers_by_def(com_cfg, "ComSignal"):
            d_key = ipdu_dir.get(sig_to_ipdu.get(sig.short_name, ""), "UNASSIGNED")
            sig_by_dir.setdefault(d_key, []).append(sig)

        return ipdu_by_dir, sig_by_dir

    def preview_recompute_handle_ids(
        self, modules: Iterable[str] = ("CanIf", "PduR", "Com", "CanNm", "IpduM", "SecOC")
    ) -> Dict[str, List[Tuple[str, str, Optional[int], int]]]:
        """Read-only preview of ``recompute_handle_ids`` returning per-module ``(container, param, old, new)`` changes."""
        mod_set = set(modules)
        plan: Dict[str, List[Tuple[str, str, Optional[int], int]]] = {}

        def _collect_seq(mod: str, containers: List[EcucContainerValue], param_name: str) -> None:
            changes = plan.setdefault(mod, [])
            for idx, c in enumerate(containers):
                cur = _param_int(c, param_name)
                if cur == idx:
                    continue
                changes.append((c.short_name, param_name, cur, idx))

        if "CanIf" in mod_set and self._cfg("CanIf") is not None:
            canif_cfg = self._cfg("CanIf")
            _collect_seq("CanIf", list(_iter_containers_by_def(canif_cfg, "CanIfTxPduCfg")), "CanIfTxPduId")
            _collect_seq("CanIf", list(_iter_containers_by_def(canif_cfg, "CanIfRxPduCfg")), "CanIfRxPduId")

        if "PduR" in mod_set and self._cfg("PduR") is not None:
            pdur_cfg = self._cfg("PduR")
            _, src_recompute_groups, dest_groups = self._group_pdur_handle_containers(pdur_cfg)
            for group in src_recompute_groups.values():
                _collect_seq("PduR", group, "PduRSourcePduHandleId")
            for group in dest_groups.values():
                _collect_seq("PduR", group, "PduRDestPduHandleId")

        if "Com" in mod_set and self._cfg("Com") is not None:
            ipdu_by_dir, sig_by_dir = self._group_com_handle_containers(self._cfg("Com"))
            for group in ipdu_by_dir.values():
                _collect_seq("Com", group, "ComIPduHandleId")
            for group in sig_by_dir.values():
                _collect_seq("Com", group, "ComHandleId")

        if "CanNm" in mod_set and self._cfg("CanNm") is not None:
            cannm_cfg = self._cfg("CanNm")
            _collect_seq("CanNm", list(_iter_containers_by_def(cannm_cfg, "CanNmRxPdu")), "CanNmRxPduId")
            _collect_seq("CanNm", list(_iter_containers_by_def(cannm_cfg, "CanNmTxPdu")), "CanNmTxConfirmationPduId")

        if "IpduM" in mod_set and self._cfg("IpduM") is not None:
            ipdum_cfg = self._cfg("IpduM")
            _collect_seq("IpduM", list(_iter_containers_by_def(ipdum_cfg, "IpduMTxRequest")), "IpduMTxConfirmationPduId")
            _collect_seq("IpduM", list(_iter_containers_by_def(ipdum_cfg, "IpduMTxStaticPart")), "IpduMTxStaticHandleId")
            _collect_seq("IpduM", list(_iter_containers_by_def(ipdum_cfg, "IpduMTxDynamicPart")), "IpduMTxDynamicHandleId")
            _collect_seq("IpduM", list(_iter_containers_by_def(ipdum_cfg, "IpduMRxIndication")), "IpduMRxHandleId")

        if "SecOC" in mod_set and self._cfg("SecOC") is not None:
            secoc_cfg = self._cfg("SecOC")
            _collect_seq("SecOC", list(_iter_containers_by_def(secoc_cfg, "SecOCTxAuthenticPduLayer")), "SecOCTxAuthenticLayerPduId")
            _collect_seq("SecOC", list(_iter_containers_by_def(secoc_cfg, "SecOCTxSecuredPdu")), "SecOCTxSecuredLayerPduId")
            _collect_seq("SecOC", list(_iter_containers_by_def(secoc_cfg, "SecOCRxSecuredPdu")), "SecOCRxSecuredLayerPduId")

        return {mod: items for mod, items in plan.items() if items}

    def recompute_handle_ids(
        self, modules: Iterable[str] = ("CanIf", "PduR", "Com", "CanNm", "IpduM", "SecOC")
    ) -> Dict[str, int]:
        """Re-assign dense 0..N-1 HandleIds per namespace across loaded communication modules."""
        mod_set = set(modules)
        counts: Dict[str, int] = {}

        def _assign_seq(mod: str, containers: List[EcucContainerValue], param_name: str) -> int:
            changed = 0
            for idx, c in enumerate(containers):
                cur = _param_int(c, param_name)
                if cur == idx:
                    continue
                try:
                    self._set_param(mod, c, param_name, idx, "ECUC-INTEGER-PARAM-DEF")
                    changed += 1
                except PreLockedError:
                    continue
            return changed

        if "CanIf" in mod_set and self._cfg("CanIf") is not None:
            canif_cfg = self._cfg("CanIf")
            tx_cnt = _assign_seq("CanIf", list(_iter_containers_by_def(canif_cfg, "CanIfTxPduCfg")), "CanIfTxPduId")
            rx_cnt = _assign_seq("CanIf", list(_iter_containers_by_def(canif_cfg, "CanIfRxPduCfg")), "CanIfRxPduId")
            counts["CanIf"] = tx_cnt + rx_cnt

        if "PduR" in mod_set and self._cfg("PduR") is not None:
            pdur_cfg = self._cfg("PduR")
            _, src_recompute_groups, dest_groups = self._group_pdur_handle_containers(pdur_cfg)
            src_cnt = sum(
                _assign_seq("PduR", group, "PduRSourcePduHandleId")
                for group in src_recompute_groups.values()
            )
            dst_cnt = sum(
                _assign_seq("PduR", group, "PduRDestPduHandleId")
                for group in dest_groups.values()
            )
            counts["PduR"] = src_cnt + dst_cnt

        if "Com" in mod_set and self._cfg("Com") is not None:
            ipdu_by_dir, sig_by_dir = self._group_com_handle_containers(self._cfg("Com"))
            ipdu_cnt = sum(_assign_seq("Com", group, "ComIPduHandleId") for group in ipdu_by_dir.values())
            sig_cnt = sum(_assign_seq("Com", group, "ComHandleId") for group in sig_by_dir.values())
            counts["Com"] = ipdu_cnt + sig_cnt

        if "CanNm" in mod_set and self._cfg("CanNm") is not None:
            cannm_cfg = self._cfg("CanNm")
            nm_rx = _assign_seq("CanNm", list(_iter_containers_by_def(cannm_cfg, "CanNmRxPdu")), "CanNmRxPduId")
            nm_tx = _assign_seq(
                "CanNm", list(_iter_containers_by_def(cannm_cfg, "CanNmTxPdu")), "CanNmTxConfirmationPduId"
            )
            counts["CanNm"] = nm_rx + nm_tx

        if "IpduM" in mod_set and self._cfg("IpduM") is not None:
            ipdum_cfg = self._cfg("IpduM")
            counts["IpduM"] = (
                _assign_seq("IpduM", list(_iter_containers_by_def(ipdum_cfg, "IpduMTxRequest")), "IpduMTxConfirmationPduId")
                + _assign_seq("IpduM", list(_iter_containers_by_def(ipdum_cfg, "IpduMTxStaticPart")), "IpduMTxStaticHandleId")
                + _assign_seq("IpduM", list(_iter_containers_by_def(ipdum_cfg, "IpduMTxDynamicPart")), "IpduMTxDynamicHandleId")
                + _assign_seq("IpduM", list(_iter_containers_by_def(ipdum_cfg, "IpduMRxIndication")), "IpduMRxHandleId")
            )

        if "SecOC" in mod_set and self._cfg("SecOC") is not None:
            secoc_cfg = self._cfg("SecOC")
            counts["SecOC"] = (
                _assign_seq("SecOC", list(_iter_containers_by_def(secoc_cfg, "SecOCTxAuthenticPduLayer")), "SecOCTxAuthenticLayerPduId")
                + _assign_seq("SecOC", list(_iter_containers_by_def(secoc_cfg, "SecOCTxSecuredPdu")), "SecOCTxSecuredLayerPduId")
                + _assign_seq("SecOC", list(_iter_containers_by_def(secoc_cfg, "SecOCRxSecuredPdu")), "SecOCRxSecuredLayerPduId")
            )

        return counts

    # ------------------------------------------------------------------
    # CanNm, PNC, ComGwMapping, IpduM, SecOC & Deep Solving Delegates
    # ------------------------------------------------------------------

    def get_cannm_global_config(self) -> Optional[CanNmGlobalConfigInfo]:
        from .cannm_gw import get_cannm_global_config

        return get_cannm_global_config(self)

    def update_cannm_global_config(self, **kwargs: Any) -> EcucContainerValue:
        from .cannm_gw import update_cannm_global_config

        return update_cannm_global_config(self, **kwargs)

    def list_cannm_channel_rows(self) -> List[CanNmChannelRow]:
        from .cannm_gw import list_cannm_channel_rows

        return list_cannm_channel_rows(self)

    def add_cannm_channel(self, **kwargs: Any) -> EcucContainerValue:
        from .cannm_gw import add_cannm_channel

        return add_cannm_channel(self, **kwargs)

    def update_cannm_channel(self, channel_name: str, **kwargs: Any) -> EcucContainerValue:
        from .cannm_gw import update_cannm_channel

        return update_cannm_channel(self, channel_name, **kwargs)

    def delete_cannm_channel(self, channel_name: str) -> bool:
        from .cannm_gw import delete_cannm_channel

        return delete_cannm_channel(self, channel_name)

    def get_cannm_pnc_info(self) -> Optional[CanNmPncInfo]:
        from .cannm_gw import get_cannm_pnc_info

        return get_cannm_pnc_info(self)

    def update_cannm_pnc_info(self, **kwargs: Any) -> Optional[EcucContainerValue]:
        from .cannm_gw import update_cannm_pnc_info

        return update_cannm_pnc_info(self, **kwargs)

    def list_comm_pnc_rows(self) -> List[ComMPncRow]:
        from .cannm_gw import list_comm_pnc_rows

        return list_comm_pnc_rows(self)

    def add_comm_pnc(self, **kwargs: Any) -> EcucContainerValue:
        from .cannm_gw import add_comm_pnc

        return add_comm_pnc(self, **kwargs)

    def update_comm_pnc(self, pnc_name: str, **kwargs: Any) -> EcucContainerValue:
        from .cannm_gw import update_comm_pnc

        return update_comm_pnc(self, pnc_name, **kwargs)

    def delete_comm_pnc(self, pnc_name: str, *, sync_mask: bool = True) -> bool:
        from .cannm_gw import delete_comm_pnc

        return delete_comm_pnc(self, pnc_name, sync_mask=sync_mask)

    def preview_sync_pnc_filter_mask(self) -> Tuple[Dict[int, int], Dict[int, int], List[int], int, int]:
        from .cannm_gw import preview_sync_pnc_filter_mask

        return preview_sync_pnc_filter_mask(self)

    def sync_pnc_filter_mask(self) -> Dict[int, int]:
        from .cannm_gw import sync_pnc_filter_mask

        return sync_pnc_filter_mask(self)

    def list_com_gw_rows(self) -> List[ComGwMappingRow]:
        from .cannm_gw import list_com_gw_rows

        return list_com_gw_rows(self)

    def add_com_gw_mapping(self, **kwargs: Any) -> EcucContainerValue:
        from .cannm_gw import add_com_gw_mapping

        return add_com_gw_mapping(self, **kwargs)

    def add_com_gw_destination(self, mapping_name: str, dest_signal_ref: str) -> EcucContainerValue:
        from .cannm_gw import add_com_gw_destination

        return add_com_gw_destination(self, mapping_name, dest_signal_ref)

    def update_com_gw_mapping(self, mapping_name: str, **kwargs: Any) -> EcucContainerValue:
        from .cannm_gw import update_com_gw_mapping

        return update_com_gw_mapping(self, mapping_name, **kwargs)

    def remove_com_gw_destination(self, mapping_name: str, dest_container_name: str) -> bool:
        from .cannm_gw import remove_com_gw_destination

        return remove_com_gw_destination(self, mapping_name, dest_container_name)

    def delete_com_gw_mapping(self, mapping_name: str) -> bool:
        from .cannm_gw import delete_com_gw_mapping

        return delete_com_gw_mapping(self, mapping_name)

    def get_ipdum_global_config(self) -> Optional[IpduMGlobalConfigInfo]:
        from .ipdum_secoc import get_ipdum_global_config

        return get_ipdum_global_config(self)

    def update_ipdum_global_config(self, **kwargs: Any) -> EcucContainerValue:
        from .ipdum_secoc import update_ipdum_global_config

        return update_ipdum_global_config(self, **kwargs)

    def list_ipdum_pathway_rows(self) -> List[IpduMPathwayRow]:
        from .ipdum_secoc import list_ipdum_pathway_rows

        return list_ipdum_pathway_rows(self)

    def add_ipdum_pathway(self, **kwargs: Any) -> EcucContainerValue:
        from .ipdum_secoc import add_ipdum_pathway

        return add_ipdum_pathway(self, **kwargs)

    def add_ipdum_dynamic_part(self, pathway_name: str, **kwargs: Any) -> EcucContainerValue:
        from .ipdum_secoc import add_ipdum_dynamic_part

        return add_ipdum_dynamic_part(self, pathway_name, **kwargs)

    def update_ipdum_pathway(self, pathway_name: str, **kwargs: Any) -> EcucContainerValue:
        from .ipdum_secoc import update_ipdum_pathway

        return update_ipdum_pathway(self, pathway_name, **kwargs)

    def delete_ipdum_pathway(self, pathway_name: str) -> bool:
        from .ipdum_secoc import delete_ipdum_pathway

        return delete_ipdum_pathway(self, pathway_name)

    def get_secoc_global_config(self) -> Optional[SecOCGlobalConfigInfo]:
        from .ipdum_secoc import get_secoc_global_config

        return get_secoc_global_config(self)

    def update_secoc_global_config(self, **kwargs: Any) -> EcucContainerValue:
        from .ipdum_secoc import update_secoc_global_config

        return update_secoc_global_config(self, **kwargs)

    def list_secoc_pdu_rows(self) -> List[SecOCPduRow]:
        from .ipdum_secoc import list_secoc_pdu_rows

        return list_secoc_pdu_rows(self)

    def add_secoc_pdu_processing(self, **kwargs: Any) -> EcucContainerValue:
        from .ipdum_secoc import add_secoc_pdu_processing

        return add_secoc_pdu_processing(self, **kwargs)

    def update_secoc_pdu_processing(self, name: str, **kwargs: Any) -> EcucContainerValue:
        from .ipdum_secoc import update_secoc_pdu_processing

        return update_secoc_pdu_processing(self, name, **kwargs)

    def delete_secoc_pdu_processing(self, name: str) -> bool:
        from .ipdum_secoc import delete_secoc_pdu_processing

        return delete_secoc_pdu_processing(self, name)

    def wire_secoc_pdur_chain(self, processing_name: str, *, com_ipdu_name: str, canif_pdu_name: str) -> Dict[str, str]:
        from .ipdum_secoc import wire_secoc_pdur_chain

        return wire_secoc_pdur_chain(self, processing_name, com_ipdu_name=com_ipdu_name, canif_pdu_name=canif_pdu_name)

    def list_csm_job_options(self) -> List[Tuple[str, str]]:
        from .ipdum_secoc import list_csm_job_options

        return list_csm_job_options(self)

    def list_com_ipdu_group_options(self) -> List[Tuple[str, str]]:
        com_cfg = self._cfg("Com")
        if com_cfg is None:
            return []
        return [
            (c.short_name, self._container_ref_path("Com", c))
            for c in _iter_containers_by_def(com_cfg, "ComIPduGroup")
        ]

    def plan_comm_solving(self) -> CommSolvingPlan:
        from .solving import plan_comm_solving

        return plan_comm_solving(self)

    def apply_comm_solving(
        self,
        plan: Optional[CommSolvingPlan] = None,
        *,
        selected_action_ids: Optional[Iterable[str]] = None,
    ) -> CommSolvingResult:
        from .solving import apply_comm_solving

        return apply_comm_solving(self, plan, selected_action_ids=selected_action_ids)

    def get_comm_matrix_baseline(self) -> Optional[Dict[str, Any]]:
        from .update_workflow import load_comm_matrix_baseline

        return load_comm_matrix_baseline(self.project)

    def capture_comm_matrix_baseline(
        self,
        *,
        source_type: str = "active",
        source_path: str = "",
        ecu_node: str = "",
        channel_name: Optional[str] = None,
    ) -> Dict[str, Any]:
        from .update_workflow import capture_active_comm_snapshot, set_project_comm_baseline

        snap = capture_active_comm_snapshot(
            self,
            source_type=source_type,
            source_path=source_path,
            ecu_node=ecu_node,
            channel_name=channel_name,
        )
        set_project_comm_baseline(self.project, snap)
        return snap

    def plan_comm_update(self, source_path: Any, **kwargs: Any) -> CommUpdatePlan:
        from .update_workflow import plan_comm_update

        return plan_comm_update(self.project, source_path, **kwargs)

    def apply_comm_update(
        self,
        plan: CommUpdatePlan,
        *,
        resolutions: Optional[Dict[str, str]] = None,
    ) -> CommUpdateResult:
        from .update_workflow import apply_comm_update

        return apply_comm_update(self.project, plan, resolutions=resolutions)

    def format_update_audit_report(
        self,
        plan: CommUpdatePlan,
        result: Optional[CommUpdateResult] = None,
    ) -> str:
        from .update_workflow import format_update_audit_report

        return format_update_audit_report(plan, result)

    def list_comm_channel_options(self) -> List[Tuple[str, str]]:
        """Return ``(short_name, ref_path)`` pairs for loaded ``ComMChannel`` instances."""
        return [
            (c.short_name, self._container_ref_path("ComM", c))
            for c in _iter_containers_by_def(self._cfg("ComM"), "ComMChannel")
        ]

    def list_ecuc_pdu_options(self) -> List[Tuple[str, str]]:
        """Return ``(short_name, ref_path)`` pairs for loaded ``EcuC/Pdu`` instances."""
        return [
            (c.short_name, self._container_ref_path("EcuC", c))
            for c in _iter_containers_by_def(self._cfg("EcuC"), "Pdu")
        ]

    def list_com_ipdu_options(self) -> List[Tuple[str, str]]:
        """Return sorted ``(short_name, container_path)`` pairs for loaded ``ComIPdu`` instances."""
        return sorted(
            (c.short_name, _container_path("Com", c))
            for c in _iter_containers_by_def(self._cfg("Com"), "ComIPdu")
        )

    def list_com_signal_options(self, direction: Optional[str] = None) -> List[Tuple[str, str]]:
        """Return ``(label, ref_path)`` pairs for ``ComSignal``/``ComGroupSignal`` optionally filtered by TX/RX."""
        from .cannm_gw import _build_com_signal_index

        idx = _build_com_signal_index(self)
        target_dir = (direction or "").strip().upper()
        opts: List[Tuple[str, str]] = []
        for sname, (_c, ipdu_name, sig_dir, bsize, ref_path) in sorted(idx.items()):
            if target_dir and sig_dir and sig_dir != target_dir:
                continue
            size_txt = f"{bsize}b" if bsize is not None else "?b"
            label = f"{sname}  ({ipdu_name or '-'} | {sig_dir or '?'} | {size_txt})"
            opts.append((label, ref_path))
        return opts

    # ------------------------------------------------------------------
    # Cross-Module Validation Diagnostics (10 rules)
    # ------------------------------------------------------------------

    def collect_diagnostics(self) -> List[CommDiagnostic]:
        """Collect all 10 communication stack diagnostics across tabs 0..3."""
        if not self.has_comm_modules():
            return []

        diags: List[CommDiagnostic] = []

        # 1. CHANNEL_BROKEN_LINK (Tab 0)
        for ch in self.list_channel_rows():
            if ch.has_broken_link:
                mod_name = "ComM" if ch.primary_container_path.startswith("/ComM/") else "CanIf"
                diags.append(
                    CommDiagnostic(
                        severity="warning",
                        code="CHANNEL_BROKEN_LINK",
                        message=f"通信通道 '{ch.channel_name}' 的 ComM / CanSM / CanIf / Can 关联链路不完整",
                        module_name=mod_name,
                        container_path=ch.primary_container_path,
                        workbench_tab=0,
                        suggested_fix="在通信工作台页签 1 检查 CanIfCtrlCanCtrlRef 或 CanSMComMNetworkHandleRef 引用",
                    )
                )

        messages = self.list_message_rows()

        # 2. CAN_ID_DUPLICATE (Tab 1) - grouped per (direction, channel, is_extended, can_id)
        seen_ids: Dict[Tuple[str, str, bool, int], List[CommMessageRow]] = {}
        for m in messages:
            if not m.canif_pdu_name or m.can_id is None:
                continue
            is_ext = "EXTENDED" in (m.can_id_type or "").upper()
            seen_ids.setdefault((m.direction, m.channel_name or "", is_ext, m.can_id), []).append(m)
        for (_dir, _ch, _ext, _cid), dup_list in seen_ids.items():
            if len(dup_list) <= 1:
                continue
            names = ", ".join(x.canif_pdu_name for x in dup_list[:4])
            first = dup_list[0]
            diags.append(
                CommDiagnostic(
                    severity="error",
                    code="CAN_ID_DUPLICATE",
                    message=f"CanIf {first.direction} 报文存在重复 CAN ID {first.can_id_hex}：{names}",
                    module_name="CanIf",
                    container_path=first.canif_pdu_path or "/CanIf",
                    parameter_name="CanIfTxPduCanId" if first.direction == "TX" else "CanIfRxPduCanId",
                    workbench_tab=1,
                    suggested_fix="在通信工作台页签 2 修改冲突报文的 CAN ID 或帧格式（标准帧/扩展帧）",
                )
            )

        # 3. PDU_LENGTH_MISMATCH, 4. COM_ORPHAN_IPDU, 5. CANIF_ORPHAN_PDU, 6. COM_TX_PERIOD_ZERO (Tab 1)
        for m in messages:
            if m.has_length_mismatch:
                diags.append(
                    CommDiagnostic(
                        severity="warning",
                        code="PDU_LENGTH_MISMATCH",
                        message=(
                            f"报文 '{m.name}' 长度不一致：CanIf DLC={m.canif_dlc}, "
                            f"EcuC下层={m.ecuc_lower_length}, EcuC上层={m.ecuc_upper_length}"
                        ),
                        module_name="CanIf" if m.canif_pdu_path else "Com",
                        container_path=m.canif_pdu_path or m.com_ipdu_path or "/CanIf",
                        parameter_name="CanIfTxPduDlc" if m.direction == "TX" else "CanIfRxPduDlc",
                        workbench_tab=1,
                        suggested_fix="在通信工作台页签 2 重新应用 DLC 以同步 EcuC PduLength",
                        auto_fixable=True,
                    )
                )
            if m.category == "ORPHAN" and m.com_ipdu_name and not m.canif_pdu_name and self._cfg("CanIf") is not None:
                diags.append(
                    CommDiagnostic(
                        severity="warning",
                        code="COM_ORPHAN_IPDU",
                        message=f"ComIPdu '{m.com_ipdu_name}' 未关联到 CanIf / PduR 链路",
                        module_name="Com",
                        container_path=m.com_ipdu_path or f"/Com/ComConfig/{m.com_ipdu_name}",
                        parameter_name="ComPduIdRef",
                        workbench_tab=1,
                        suggested_fix="检查 PduRRoutingPath 与 CanIf PDU 引用，或通过页签 5 DBC 同步补全",
                    )
                )
            elif m.category == "ORPHAN" and m.canif_pdu_name and not m.com_ipdu_name:
                diags.append(
                    CommDiagnostic(
                        severity="warning",
                        code="CANIF_ORPHAN_PDU",
                        message=f"CanIf PDU '{m.canif_pdu_name}' 未关联上层 ComIPdu / CanTp NSDU",
                        module_name="CanIf",
                        container_path=m.canif_pdu_path,
                        parameter_name="CanIfTxPduRef" if m.direction == "TX" else "CanIfRxPduRef",
                        workbench_tab=1,
                        suggested_fix="补全 PduRRoutingPath 与 ComIPdu 或检查 UserRxIndicationUL/TxConfirmationUL",
                    )
                )
            if (
                m.direction == "TX"
                and m.com_ipdu_name
                and m.tx_mode.upper() in ("PERIODIC", "MIXED")
                and (m.cycle_time_ms is None or m.cycle_time_ms <= 0)
            ):
                diags.append(
                    CommDiagnostic(
                        severity="warning",
                        code="COM_TX_PERIOD_ZERO",
                        message=f"TX ComIPdu '{m.com_ipdu_name}' 发送模式为 {m.tx_mode} 但周期 ComTxModeTimePeriod <= 0",
                        module_name="Com",
                        container_path=m.com_ipdu_path,
                        parameter_name="ComTxModeTimePeriod",
                        workbench_tab=1,
                        suggested_fix="在通信工作台页签 2 设置合理的发送周期 (ms)",
                    )
                )

        # 7. PDUR_BROKEN_CHAIN (Tab 3)
        broken_src_paths: Set[str] = set()
        for rr in self.list_pdur_routing_rows():
            if not rr.has_broken_ref:
                continue
            if rr.dest_count <= 1:
                diags.append(
                    CommDiagnostic(
                        severity="warning",
                        code="PDUR_BROKEN_CHAIN",
                        message=f"PduRRoutingPath '{rr.path_name}' 的源/目的 EcuC PDU 引用缺失或悬空",
                        module_name="PduR",
                        container_path=rr.container_path,
                        workbench_tab=3,
                        suggested_fix="在通信工作台页签 4 核对源/目的模块及 EcuC PDU 引用",
                    )
                )
            else:
                if rr.has_broken_src and rr.path_name not in broken_src_paths:
                    broken_src_paths.add(rr.path_name)
                    diags.append(
                        CommDiagnostic(
                            severity="warning",
                            code="PDUR_BROKEN_CHAIN",
                            message=f"PduRRoutingPath '{rr.path_name}' 的源 EcuC PDU 引用缺失或悬空",
                            module_name="PduR",
                            container_path=rr.container_path,
                            workbench_tab=3,
                            suggested_fix="在通信工作台页签 4 核对源模块及源 EcuC PDU 引用",
                        )
                    )
                if rr.has_broken_dest:
                    dest_label = rr.dest_container_name or rr.dest_pdu_name or f"#{rr.dest_index}"
                    diags.append(
                        CommDiagnostic(
                            severity="warning",
                            code="PDUR_BROKEN_CHAIN",
                            message=f"PduRRoutingPath '{rr.path_name}' 的目的分支 '{dest_label}' EcuC PDU 引用缺失或悬空",
                            module_name="PduR",
                            container_path=rr.dest_container_path or rr.container_path,
                            workbench_tab=3,
                            suggested_fix="在通信工作台页签 4 核对或删除异常的目的分支",
                        )
                    )

        # 8. SIGNAL_BIT_OVERLAP & 9. SIGNAL_OUT_OF_BOUNDS (Tab 2)
        for sig in self.list_signal_rows():
            if sig.has_overlap:
                diags.append(
                    CommDiagnostic(
                        severity="error",
                        code="SIGNAL_BIT_OVERLAP",
                        message=f"信号 '{sig.signal_name}'（所属 {sig.ipdu_name}）与其他信号存在位域重叠",
                        module_name="Com",
                        container_path=sig.container_path,
                        parameter_name="ComBitPosition",
                        workbench_tab=2,
                        suggested_fix="在通信工作台页签 3 查看 8xN 帧位图并调整起始位或位长",
                    )
                )
            if sig.out_of_bounds:
                diags.append(
                    CommDiagnostic(
                        severity="error",
                        code="SIGNAL_OUT_OF_BOUNDS",
                        message=f"信号 '{sig.signal_name}'（所属 {sig.ipdu_name or '未挂载'}）位域超出所属报文 DLC 长度",
                        module_name="Com",
                        container_path=sig.container_path,
                        parameter_name="ComBitSize",
                        workbench_tab=2,
                        suggested_fix="在通信工作台页签 3 调整 ComBitPosition / ComBitSize 或增大报文 DLC",
                    )
                )

        # 10. HANDLE_ID_DUPLICATE (Tab 1 / Tab 8)
        def _check_dup_hid(
            mod: str,
            containers: Iterable[EcucContainerValue],
            pname: str,
            label: str,
            *,
            workbench_tab: int = 1,
        ) -> None:
            by_id: Dict[int, List[EcucContainerValue]] = {}
            for c in containers:
                hid = _param_int(c, pname)
                if hid is not None:
                    by_id.setdefault(hid, []).append(c)
            for hid, items in sorted(by_id.items()):
                if len(items) > 1:
                    first = items[0]
                    diags.append(
                        CommDiagnostic(
                            severity="error",
                            code="HANDLE_ID_DUPLICATE",
                            message=f"{label}存在重复句柄 {pname}={hid}（共 {len(items)} 项，含 {first.short_name}）",
                            module_name=mod,
                            container_path=_container_path(mod, first),
                            parameter_name=pname,
                            workbench_tab=workbench_tab,
                            suggested_fix="在通信工作台页签 2 点击「一键重排 HandleId」或使用一键修复",
                            auto_fixable=True,
                        )
                    )

        if self._cfg("CanIf") is not None:
            _check_dup_hid("CanIf", _iter_containers_by_def(self._cfg("CanIf"), "CanIfTxPduCfg"), "CanIfTxPduId", "CanIf TX ")
            _check_dup_hid("CanIf", _iter_containers_by_def(self._cfg("CanIf"), "CanIfRxPduCfg"), "CanIfRxPduId", "CanIf RX ")
        if self._cfg("PduR") is not None:
            src_check_groups, _, dest_groups = self._group_pdur_handle_containers(self._cfg("PduR"))
            for (src_dir, comm_tag), group in src_check_groups.items():
                _check_dup_hid("PduR", group, "PduRSourcePduHandleId", f"PduR Src ({comm_tag}/{src_dir}) ")
            for (dest_dir, comm_tag), group in dest_groups.items():
                _check_dup_hid("PduR", group, "PduRDestPduHandleId", f"PduR Dest ({comm_tag}/{dest_dir}) ")
        if self._cfg("Com") is not None:
            ipdu_by_dir, sig_by_dir = self._group_com_handle_containers(self._cfg("Com"))
            for d_key, group in ipdu_by_dir.items():
                lbl = "ComIPdu TX " if d_key == "SEND" else ("ComIPdu RX " if d_key == "RECEIVE" else f"ComIPdu ({d_key}) ")
                _check_dup_hid("Com", group, "ComIPduHandleId", lbl)
            for d_key, group in sig_by_dir.items():
                lbl = "ComSignal TX " if d_key == "TX" else ("ComSignal RX " if d_key == "RX" else "ComSignal ")
                _check_dup_hid("Com", group, "ComHandleId", lbl)
        if self._cfg("CanNm") is not None:
            cannm_cfg = self._cfg("CanNm")
            _check_dup_hid("CanNm", _iter_containers_by_def(cannm_cfg, "CanNmRxPdu"), "CanNmRxPduId", "CanNm RX ", workbench_tab=7)
            _check_dup_hid(
                "CanNm",
                _iter_containers_by_def(cannm_cfg, "CanNmTxPdu"),
                "CanNmTxConfirmationPduId",
                "CanNm TX ",
                workbench_tab=7,
            )
        if self._cfg("IpduM") is not None:
            ipdum_cfg = self._cfg("IpduM")
            _check_dup_hid("IpduM", _iter_containers_by_def(ipdum_cfg, "IpduMTxRequest"), "IpduMTxConfirmationPduId", "IpduM TX Request ", workbench_tab=8)
            _check_dup_hid("IpduM", _iter_containers_by_def(ipdum_cfg, "IpduMTxStaticPart"), "IpduMTxStaticHandleId", "IpduM TX Static ", workbench_tab=8)
            _check_dup_hid("IpduM", _iter_containers_by_def(ipdum_cfg, "IpduMTxDynamicPart"), "IpduMTxDynamicHandleId", "IpduM TX Dynamic ", workbench_tab=8)
            _check_dup_hid("IpduM", _iter_containers_by_def(ipdum_cfg, "IpduMRxIndication"), "IpduMRxHandleId", "IpduM RX Indication ", workbench_tab=8)
        if self._cfg("SecOC") is not None:
            secoc_cfg = self._cfg("SecOC")
            _check_dup_hid("SecOC", _iter_containers_by_def(secoc_cfg, "SecOCTxAuthenticPduLayer"), "SecOCTxAuthenticLayerPduId", "SecOC TX Authentic ", workbench_tab=8)
            _check_dup_hid("SecOC", _iter_containers_by_def(secoc_cfg, "SecOCTxSecuredPdu"), "SecOCTxSecuredLayerPduId", "SecOC TX Secured ", workbench_tab=8)
            _check_dup_hid("SecOC", _iter_containers_by_def(secoc_cfg, "SecOCRxSecuredPdu"), "SecOCRxSecuredLayerPduId", "SecOC RX Secured ", workbench_tab=8)

        # 11. COM_SIGNAL_GROUP_BROKEN / 12. COM_IPDU_GROUP_BROKEN (Tab 6)
        com_cfg = self._cfg("Com")
        if com_cfg is not None:
            known_sigs = {c.short_name for c in _iter_containers_by_def(com_cfg, "ComSignal")}
            known_ipdus = {c.short_name for c in _iter_containers_by_def(com_cfg, "ComIPdu")}
            for grp in _iter_containers_by_def(com_cfg, "ComSignalGroup"):
                members = [_ar_leaf(r.value_ref) for r in _get_all_refs(grp, "ComSignalRefs") if r.value_ref]
                bad = [m for m in members if m not in known_sigs]
                if bad:
                    diags.append(
                        CommDiagnostic(
                            severity="error",
                            code="COM_SIGNAL_GROUP_BROKEN",
                            message=f"ComSignalGroup '{grp.short_name}' 引用了不存在的信号：{', '.join(bad)}",
                            module_name="Com",
                            container_path=_container_path("Com", grp),
                            parameter_name="ComSignalRefs",
                            workbench_tab=5,
                            suggested_fix="在通信工作台页签 6 检查信号组成员引用或使用一键修复清理",
                            auto_fixable=True,
                        )
                    )
            known_ipdu_groups = {c.short_name for c in _iter_containers_by_def(com_cfg, "ComIPduGroup")}
            for grp in _iter_containers_by_def(com_cfg, "ComIPduGroup"):
                members = [_ar_leaf(r.value_ref) for r in _get_all_refs(grp, "ComIPduRef") if r.value_ref]
                bad = [m for m in members if m not in known_ipdus]
                if bad:
                    diags.append(
                        CommDiagnostic(
                            severity="error",
                            code="COM_IPDU_GROUP_BROKEN",
                            message=f"ComIPduGroup '{grp.short_name}' 引用了不存在的 IPdu：{', '.join(bad)}",
                            module_name="Com",
                            container_path=_container_path("Com", grp),
                            parameter_name="ComIPduRef",
                            workbench_tab=5,
                            suggested_fix="在通信工作台页签 6 检查 IPdu 组成员引用或使用一键修复清理",
                            auto_fixable=True,
                        )
                    )
            for ipdu in _iter_containers_by_def(com_cfg, "ComIPdu"):
                grefs = [_ar_leaf(r.value_ref) for r in _get_all_refs(ipdu, "ComIPduGroupRef") if r.value_ref]
                bad_g = [g for g in grefs if g not in known_ipdu_groups]
                if bad_g:
                    diags.append(
                        CommDiagnostic(
                            severity="error",
                            code="COM_IPDU_GROUP_BROKEN",
                            message=f"ComIPdu '{ipdu.short_name}' 引用了不存在的 IPdu 组：{', '.join(bad_g)}",
                            module_name="Com",
                            container_path=_container_path("Com", ipdu),
                            parameter_name="ComIPduGroupRef",
                            workbench_tab=5,
                            suggested_fix="在通信工作台页签 6 检查 ComIPduGroupRef 引用或使用一键修复清理",
                            auto_fixable=True,
                        )
                    )

        # 13. CAN_HARDWARE_OBJECT_MISSING / 14. CAN_FILTER_MISSING / 15. CAN_POLLING_PERIOD_MISSING (Tab 7)
        # Stub-safety: only surface gaps when the Can module already has mailbox objects in progress;
        # a fresh project with zero CanHardwareObject is treated as unconfigured, not broken.
        can_cfg = self._cfg("Can")
        if can_cfg is not None:
            from .can_mailbox import plan_can_mailbox_sync  # lazy: avoid circular import

            existing_hw = any(
                _ar_leaf(getattr(c, "definition_ref", None) or "") == "CanHardwareObject"
                for c in _iter_containers_by_def(can_cfg, "CanHardwareObject")
            ) or any(
                getattr(c, "sub_containers", None)
                and any(_ar_leaf(getattr(s, "definition_ref", None) or "") == "CanHardwareObject" for s in c.sub_containers)
                for c in _iter_containers_by_def(can_cfg, "CanConfigSet")
            )
            if existing_hw:
                mailbox_plan = plan_can_mailbox_sync(self.project)
                for item in mailbox_plan.items:
                    if item.action != "create":
                        continue
                    if item.kind in ("CAN_HARDWARE_OBJECT_RX", "CAN_HARDWARE_OBJECT_TX"):
                        hdl_tag = "CanIfHrhCfg" if item.kind == "CAN_HARDWARE_OBJECT_RX" else "CanIfHthCfg"
                        diags.append(
                            CommDiagnostic(
                                severity="error",
                                code="CAN_HARDWARE_OBJECT_MISSING",
                                message=(
                                    f"{hdl_tag} '{item.handle_name}' 缺少 CanHardwareObject "
                                    f"{item.hoh_name} → {item.controller_name}"
                                ),
                                module_name="Can",
                                container_path=item.container_path or "/Can",
                                parameter_name="CanHardwareObject",
                                workbench_tab=6,
                                suggested_fix="在通信工作台页签 7 点击「生成缺失配置」自动派生 Can 邮箱",
                                auto_fixable=True,
                            )
                        )
                    elif item.kind == "CAN_HW_FILTER":
                        diags.append(
                            CommDiagnostic(
                                severity="warning",
                                code="CAN_FILTER_MISSING",
                                message=(
                                    f"CanIfHrhCfg '{item.handle_name}' 的 CanHardwareObject "
                                    f"缺少硬件滤波器（覆盖 {item.can_id_hex or 'CAN ID'}）"
                                ),
                                module_name="Can",
                                container_path=item.container_path or "/Can",
                                parameter_name="CanHwFilter",
                                workbench_tab=6,
                                suggested_fix="在通信工作台页签 7 生成缺失的滤波器",
                                auto_fixable=True,
                            )
                        )
                    elif item.kind == "CAN_MAINFUNCTION_PERIOD_REF":
                        diags.append(
                            CommDiagnostic(
                                severity="warning",
                                code="CAN_POLLING_PERIOD_MISSING",
                                message=(
                                    f"控制器 {item.controller_name} 的 {item.handle_name} "
                                    f"在轮询模式下缺少 CanMainFunctionRWPeriod 引用"
                                ),
                                module_name="Can",
                                container_path=item.container_path or "/Can",
                                parameter_name="CanMainFunctionRWPeriodRef",
                                workbench_tab=6,
                                suggested_fix="在通信工作台页签 7 生成 Poll 周期并挂载",
                                auto_fixable=True,
                            )
                        )

        # 16/17. EXTRACT_SIGNAL_UNMAPPED / EXTRACT_PDU_UNMAPPED (Tab 5, sync-scoped)
        if getattr(self.project, "communication_extract_sync_ran", False):
            try:
                from pathlib import Path
                from ...generator.rte.extractor import RteModelExtractor
                from ...generator.rte.swc_parser import SwcSystemIndex

                swc_idx = RteModelExtractor._load_swc_index(self.project)
                if not swc_idx:
                    sync_dir = getattr(self.project, "communication_extract_sync_dir", "")
                    if sync_dir and Path(sync_dir).is_dir():
                        swc_idx = SwcSystemIndex.load_directory(Path(sync_dir))
                if swc_idx:
                    msg_rows = self.list_message_rows()
                    sig_rows = self.list_signal_rows()
                    for frame in swc_idx.ipdu_frames():
                        matched = any(
                            (r.can_id is not None and frame.can_id is not None and r.can_id == frame.can_id)
                            or r.name == frame.pdu_short_name
                            or r.name.startswith(f"{frame.pdu_short_name}_")
                            for r in msg_rows
                        )
                        if not matched:
                            diags.append(
                                CommDiagnostic(
                                    severity="warning",
                                    code="EXTRACT_PDU_UNMAPPED",
                                    message=(
                                        f"System Extract PDU '{frame.pdu_short_name}' "
                                        f"尚未同步到通信矩阵"
                                    ),
                                    module_name="EcuC",
                                    container_path="/EcuC",
                                    parameter_name="Pdu",
                                    workbench_tab=4,
                                    suggested_fix="在通信工作台页签 5 选择 System Extract 目录并应用同步",
                                )
                            )
                        for sig in frame.signals:
                            if sig.system_signal_name and not any(
                                _ar_leaf(s.system_signal_ref) == sig.system_signal_name
                                or s.system_signal_name == sig.system_signal_name
                                or s.signal_name == sig.system_signal_name
                                for s in sig_rows
                            ):
                                diags.append(
                                    CommDiagnostic(
                                        severity="warning",
                                        code="EXTRACT_SIGNAL_UNMAPPED",
                                        message=(
                                            f"SystemSignal '{sig.system_signal_name}' "
                                            f"无对应 ComSignal 目标"
                                        ),
                                        module_name="Com",
                                        container_path="/Com",
                                        parameter_name="ComSignal",
                                        workbench_tab=4,
                                        suggested_fix="在通信工作台页签 5 重新同步以派生缺失信号",
                                    )
                                )
            except Exception:
                pass

        # 18..42 CanNm/PNC, ComGwMapping, IpduM, SecOC & Deep Period / CanHwFilter checks
        from .cannm_gw import collect_cannm_diagnostics, collect_cannm_pnc_diagnostics, collect_com_gw_diagnostics
        from .ethsm import collect_ethsm_diagnostics
        from .ipdum_secoc import collect_ipdum_diagnostics, collect_secoc_diagnostics
        from .nm import collect_nm_diagnostics
        from .solving import collect_can_filter_coverage_diagnostics, collect_period_divisibility_diagnostics
        from .udpnm import collect_udpnm_diagnostics

        diags.extend(collect_cannm_diagnostics(self))
        diags.extend(collect_cannm_pnc_diagnostics(self))
        diags.extend(collect_com_gw_diagnostics(self))
        diags.extend(collect_ipdum_diagnostics(self))
        diags.extend(collect_secoc_diagnostics(self))
        diags.extend(collect_period_divisibility_diagnostics(self))
        diags.extend(collect_can_filter_coverage_diagnostics(self))
        diags.extend(collect_udpnm_diagnostics(self))
        diags.extend(collect_ethsm_diagnostics(self))
        diags.extend(collect_nm_diagnostics(self))

        return diags
