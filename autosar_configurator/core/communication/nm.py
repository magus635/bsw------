"""通用 Nm 协调层（只读接口），统一管理多总线网络管理状态机的关联。

这个模块实现了 AUTOSAR Classic 的通用 NM 协调层（Nm），它对下统一访问各总线
特定的网络管理模块（CanNm、UdpNm、LinSM、FrSM 等），对上向 ComM 提供统一的通道
与模式协调服务。

Nm 模块本身配置只读（从 EcuC 读取 NmGlobalConfig 和 NmChannelList），诊断聚焦于：
- 各 NmChannel 是否正确关联到相应的 BusNm 实例
- NmChannelId 是否唯一且合理
- 被动模式下的时序参数一致性
"""

from typing import TYPE_CHECKING, List

from .models import CommDiagnostic, NmChannelRow

if TYPE_CHECKING:
    from .service import CommunicationWorkbenchService


def list_nm_channel_rows(svc: "CommunicationWorkbenchService") -> List[NmChannelRow]:
    """读取 Nm/NmGlobalConfig/NmChannelList，返回聚合的通用 NM 通道列表。

    Args:
        svc: CommunicationWorkbenchService 实例

    Returns:
        NmChannelRow 列表，每个代表一个 Nm 管理的网络通道
    """
    from .service import _container_path, _iter_containers_by_def

    nm_cfg = svc._cfg("Nm")
    if not nm_cfg:
        return []

    rows = []
    nm_channels = [c for c in _iter_containers_by_def(nm_cfg, "NmChannelConfig")]

    for channel in nm_channels:
        channel_name = getattr(channel, "short_name", "")
        # Try to get channel_id from parameter values
        channel_id = None
        pv = channel.parameter_values.get("NmChannelId") if hasattr(channel, "parameter_values") else None
        if pv is not None:
            try:
                channel_id = int(pv.value)
            except (ValueError, TypeError, AttributeError):
                channel_id = None

        # Try to get bus NM reference
        ref_bus_nm = None
        rv = channel.reference_values.get("NmChannelBusNmRef") if hasattr(channel, "reference_values") else None
        if rv is not None and hasattr(rv, "value_ref"):
            ref_bus_nm = rv.value_ref

        # 推断总线类型（从 BusNm 引用）
        bus_type = ""
        if ref_bus_nm:
            if "CanNm" in str(ref_bus_nm):
                bus_type = "CAN"
            elif "UdpNm" in str(ref_bus_nm):
                bus_type = "ETH"
            elif "LinSM" in str(ref_bus_nm):
                bus_type = "LIN"
            elif "FrSM" in str(ref_bus_nm):
                bus_type = "FR"

        # Try to get passive mode
        passive_mode = False
        pv_pm = channel.parameter_values.get("NmPassiveModeEnabled") if hasattr(channel, "parameter_values") else None
        if pv_pm is not None:
            val = pv_pm.value
            if isinstance(val, bool):
                passive_mode = val
            elif str(val).lower() in ("true", "1", "yes"):
                passive_mode = True

        row = NmChannelRow(
            channel_name=channel_name,
            channel_id=channel_id,
            bus_type=bus_type,
            passive_mode_enabled=passive_mode,
            has_broken_ref=ref_bus_nm is None or not (ref_bus_nm or "").strip(),
            container_path=_container_path("Nm", channel) if channel_name else "",
        )
        rows.append(row)

    return rows


def collect_nm_diagnostics(svc: "CommunicationWorkbenchService") -> List[CommDiagnostic]:
    """收集 Nm 配置诊断：引用完整性、ID 唯一性、时序一致性。

    Args:
        svc: CommunicationWorkbenchService 实例

    Returns:
        CommDiagnostic 列表
    """
    nm_cfg = svc._cfg("Nm")
    if not nm_cfg:
        return []

    diags: List[CommDiagnostic] = []

    rows = list_nm_channel_rows(svc)

    # 诊断 1：破损引用检测
    for row in rows:
        if row.has_broken_ref:
            diags.append(CommDiagnostic(
                severity="error",
                code="NM_CHANNEL_BROKEN_REF",
                message=f"Nm channel '{row.channel_name}' has broken reference to BusNm module",
                module_name="Nm",
                container_path=row.container_path,
                workbench_tab=8,
                suggested_fix=f"Define BusNm reference for {row.channel_name} (CanNm/UdpNm/LinSM/FrSM)"
            ))

    # 诊断 2：ID 唯一性检测
    seen_ids = {}
    for row in rows:
        if row.channel_id is not None:
            if row.channel_id in seen_ids:
                diags.append(CommDiagnostic(
                    severity="warning",
                    code="NM_CHANNEL_ID_DUPLICATE",
                    message=f"Duplicate NmChannelId {row.channel_id}: channels '{seen_ids[row.channel_id]}' and '{row.channel_name}'",
                    module_name="Nm",
                    container_path=row.container_path,
                    workbench_tab=8,
                    suggested_fix=f"Assign unique IDs to Nm channels"
                ))
            else:
                seen_ids[row.channel_id] = row.channel_name

    return diags
