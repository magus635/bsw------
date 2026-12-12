"""DaVinci Stage-1 Project Update orchestration service.

Unifies DBC / System Extract 3-way communication merge, RTE SWC/BSW discovery
synchronization, pre-commit snapshots for single-step undo, and audit summaries.
"""

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional

from .communication.models import CommUpdatePlan, CommUpdateResult
from .communication.service import CommunicationWorkbenchService
from ..generator.rte.workbench_service import RteWorkbenchService


@dataclass
class ProjectInputInventory:
    """Discovered system inputs available for Stage-1 Project Update."""

    dbc_files: List[Path] = field(default_factory=list)
    extract_dirs: List[Path] = field(default_factory=list)
    swc_arxml_files: List[Path] = field(default_factory=list)
    ib_arxml_files: List[Path] = field(default_factory=list)


@dataclass
class ProjectUpdatePreview:
    """Preview plan combining Communication 3-way merge and RTE discovery/sync."""

    comm_source: Optional[Path] = None
    comm_plan: Optional[CommUpdatePlan] = None
    unregistered_swcs: List[str] = field(default_factory=list)
    missing_ea_count: int = 0
    unmapped_data_count: int = 0
    unconnected_service_count: int = 0
    notes: List[str] = field(default_factory=list)


@dataclass
class ProjectUpdateApplyResult:
    """Combined result and undo snapshots produced by executing Project Update."""

    comm_result: Optional[CommUpdateResult] = None
    swcs_registered: int = 0
    eas_synced: int = 0
    data_matched: int = 0
    services_connected: int = 0
    preserved_user_count: int = 0
    audit_text: str = ""
    before_snapshots: Dict[str, Any] = field(default_factory=dict)
    after_snapshots: Dict[str, Any] = field(default_factory=dict)
    mutated: bool = False


class ProjectUpdateService:
    """Stateless orchestrator implementing DaVinci Stage-1 Project Update."""

    @staticmethod
    def _project_root(project: Any) -> Optional[Path]:
        p = getattr(project, "path", None)
        if not p:
            return None
        try:
            root = Path(p).parent
        except OSError:
            return None
        return root if root.is_dir() else None

    @classmethod
    def discover_inputs(cls, project: Any) -> ProjectInputInventory:
        """Scan project ``system/`` and external models for DBC, Extract, SWC, and IB inputs."""
        inv = ProjectInputInventory()
        root = cls._project_root(project)
        seen_dbc = set()
        seen_arxml = set()

        # Check ExternalModelIndex sources if loaded
        ext = getattr(project, "external_models", None)
        srcs = getattr(ext, "sources", None) or getattr(ext, "files", None) or []
        src_iter = srcs.values() if isinstance(srcs, dict) else srcs
        for s in src_iter:
            p_raw = getattr(s, "path", s)
            if not p_raw:
                continue
            fp = Path(str(p_raw))
            if not fp.is_file():
                continue
            low = fp.name.lower()
            if low.endswith(".dbc") and str(fp) not in seen_dbc:
                inv.dbc_files.append(fp)
                seen_dbc.add(str(fp))

        if root is not None:
            for d in (
                root / "system",
                root / "Config/System",
                root / "Config/Developer",
                root / "Config/ServiceComponents",
            ):
                if not d.is_dir():
                    continue
                has_extract_xml = False
                for fp in sorted(d.rglob("*")):
                    if not fp.is_file():
                        continue
                    fp_str = str(fp)
                    low = fp.name.lower()
                    if low.endswith(".dbc") and fp_str not in seen_dbc:
                        inv.dbc_files.append(fp)
                        seen_dbc.add(fp_str)
                    elif low.endswith("_ib_bswmd.arxml") and fp_str not in seen_arxml:
                        inv.ib_arxml_files.append(fp)
                        seen_arxml.add(fp_str)
                    elif low.endswith(".arxml") and fp_str not in seen_arxml:
                        inv.swc_arxml_files.append(fp)
                        seen_arxml.add(fp_str)
                        if "extract" in low or "communication" in low or d.name.lower() == "system":
                            has_extract_xml = True
                if has_extract_xml and d not in inv.extract_dirs:
                    inv.extract_dirs.append(d)
        return inv

    @classmethod
    def preview_update(
        cls,
        project: Any,
        *,
        comm_source: Optional[Path] = None,
        ecu_node: str = "",
        channel_name: Optional[str] = None,
        include_comm_merge: bool = True,
        include_rte_sync: bool = True,
    ) -> ProjectUpdatePreview:
        """Compute non-mutating 3-way communication diff and RTE discovery summary."""
        preview = ProjectUpdatePreview(comm_source=comm_source)
        managers = getattr(project, "module_managers", None) or {}

        if include_comm_merge and comm_source is not None:
            comm_svc = CommunicationWorkbenchService(project)
            if comm_svc.has_comm_modules():
                try:
                    preview.comm_plan = comm_svc.plan_comm_update(
                        comm_source,
                        ecu_node=ecu_node,
                        channel_name=channel_name,
                    )
                except Exception as exc:
                    preview.notes.append(f"通信三路合并预演提示：{exc}")
            else:
                preview.notes.append("当前工程未加载 CAN 通信模块，跳过通信三路合并。")

        if include_rte_sync and "Rte" in managers:
            rte_svc = RteWorkbenchService(project)
            rte_svc.reload_ib_index()
            rte_svc.reload_swc_index()
            preview.unregistered_swcs = [
                (p.short_name if hasattr(p, "short_name") else p[0])
                for p in rte_svc.discover_unregistered_swc_prototypes()
            ]
            preview.missing_ea_count = sum(1 for r in rte_svc.list_exclusive_area_rows() if not r.configured)
            preview.unmapped_data_count = sum(
                1 for r in rte_svc.list_data_mapping_rows() if r.status in ("unmapped", "broken_com")
            )
            preview.unconnected_service_count = sum(
                1
                for r in rte_svc.list_service_port_rows()
                if r.status == "broken" or (r.status == "unconnected" and (r.is_service or r.interface_kind in ("CS", "MODE")))
            )

        return preview

    @classmethod
    def apply_update(
        cls,
        project: Any,
        preview: ProjectUpdatePreview,
        *,
        comm_resolutions: Optional[Dict[str, str]] = None,
        sync_swcs: bool = True,
        sync_eas: bool = True,
        auto_match_data: bool = False,
        auto_connect_services: bool = False,
    ) -> ProjectUpdateApplyResult:
        """Execute approved Stage-1 updates while preserving User-Defined settings and producing undo snapshots."""
        res = ProjectUpdateApplyResult()
        managers = getattr(project, "module_managers", None) or {}
        comm_svc = CommunicationWorkbenchService(project)
        rte_svc = RteWorkbenchService(project) if "Rte" in managers else None

        before_snaps: Dict[str, Any] = {}
        if comm_svc.has_comm_modules():
            before_snaps.update(comm_svc.capture_snapshots())
        if rte_svc is not None:
            rte_snap = rte_svc.capture_snapshot()
            if rte_snap is not None:
                before_snaps["Rte"] = rte_snap
        res.before_snapshots = before_snaps

        audit_lines: List[str] = []

        if preview.comm_plan is not None and comm_svc.has_comm_modules():
            eff_res: Dict[str, str] = {}
            for item in preview.comm_plan.items:
                if item.change_kind in ("conflict", "delete_conflict", "local_preserved"):
                    eff_res[item.item_id] = "keep_local"
            if comm_resolutions:
                eff_res.update(comm_resolutions)
            comm_res = comm_svc.apply_comm_update(preview.comm_plan, resolutions=eff_res)
            res.comm_result = comm_res
            res.preserved_user_count += int(getattr(comm_res, "preserved_local_fields", 0))
            if (
                comm_res.added_messages
                or comm_res.updated_messages
                or comm_res.deleted_messages
                or comm_res.added_signals
                or comm_res.updated_signals
                or comm_res.deleted_signals
                or comm_res.updated_signal_groups
            ):
                res.mutated = True
            audit_lines.append(comm_svc.format_update_audit_report(preview.comm_plan, comm_res))

        if rte_svc is not None:
            rte_steps: List[str] = []
            if sync_swcs:
                added_swcs = rte_svc.sync_swc_instances_from_composition()
                res.swcs_registered = added_swcs
                if added_swcs > 0:
                    res.mutated = True
                    rte_steps.append(f"SWC 实例登记 +{added_swcs}")
            if sync_eas:
                eas_created, locked = rte_svc._sync_missing_exclusive_areas_detailed()
                res.eas_synced = eas_created
                if eas_created > 0:
                    res.mutated = True
                    rte_steps.append(f"BSW 临界区同步 +{eas_created}")
                if locked:
                    res.preserved_user_count += len(locked)
                    rte_steps.append(f"保留 Pre 锁 {len(locked)} 项")
            if auto_match_data:
                matched = rte_svc.auto_match_data_mappings()
                res.data_matched = matched
                if matched > 0:
                    res.mutated = True
                    rte_steps.append(f"自动匹配 ComSignal {matched} 项")
            if auto_connect_services:
                connected = rte_svc.auto_connect_service_ports()
                res.services_connected = connected
                if connected > 0:
                    res.mutated = True
                    rte_steps.append(f"自动连接服务端口 {connected} 项")
            if rte_steps:
                audit_lines.append("[RTE / SchM 同步] " + "；".join(rte_steps))
            else:
                audit_lines.append("[RTE / SchM 同步] 无需新增 SWC 或临界区变更")

        after_snaps: Dict[str, Any] = {}
        if comm_svc.has_comm_modules():
            after_snaps.update(comm_svc.capture_snapshots())
        if rte_svc is not None:
            rte_snap_after = rte_svc.capture_snapshot()
            if rte_snap_after is not None:
                after_snaps["Rte"] = rte_snap_after
        res.after_snapshots = after_snaps
        res.audit_text = "\n\n".join(audit_lines) if audit_lines else "本次 Project Update 未产生配置变更。"
        return res
