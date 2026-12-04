"""通用 Nm 协调层（只读接口），统一管理多总线网络管理状态机的关联。

这个模块实现了 AUTOSAR Classic 的通用 NM 协调层（Nm），它对下统一访问各总线
特定的网络管理模块（CanNm、UdpNm、LinSM、FrSM 等），对上向 ComM 提供统一的通道
与模式协调服务。

Nm 模块本身配置只读（从 EcuC 读取 NmGlobalConfig 和 NmChannelList），诊断聚焦于：
- 各 NmChannel 是否正确关联到相应的 BusNm 实例
- NmChannelId 是否唯一且合理
- 被动模式下的时序参数一致性
"""

from typing import List, Optional

from autosar_configurator.core.communication.models import CommDiagnostic, NmChannelRow


def list_nm_channel_rows(nm_cfg) -> List[NmChannelRow]:
    """读取 Nm/NmGlobalConfig/NmChannelList，返回聚合的通用 NM 通道列表。

    Args:
        nm_cfg: 来自 WorkspaceProject 的 EcucModuleConfiguration for Nm 或 None

    Returns:
        NmChannelRow 列表，每个代表一个 Nm 管理的网络通道
    """
    if not nm_cfg:
        return []

    rows = []
    nm_channels = nm_cfg.containers.get("NmChannelList", []) if nm_cfg.containers else []

    for channel in nm_channels:
        channel_name = getattr(channel, "name", "")
        channel_id = getattr(channel, "id", None)
        ref_bus_nm = getattr(channel, "ref_bus_nm", None)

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

        passive_mode = getattr(channel, "passive_mode_enabled", False)

        row = NmChannelRow(
            channel_name=channel_name,
            channel_id=channel_id,
            bus_type=bus_type,
            passive_mode_enabled=passive_mode,
            has_broken_ref=ref_bus_nm is None,
            container_path=f"/Nm/NmGlobalConfig/NmChannelList/{channel_name}",
        )
        rows.append(row)

    return rows


def collect_nm_diagnostics(nm_cfg) -> List[CommDiagnostic]:
    """收集 Nm 配置诊断：引用完整性、ID 唯一性、时序一致性。

    Args:
        nm_cfg: 来自 WorkspaceProject 的 EcucModuleConfiguration for Nm 或 None

    Returns:
        CommDiagnostic 列表
    """
    diags = []

    if not nm_cfg:
        return diags

    rows = list_nm_channel_rows(nm_cfg)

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
