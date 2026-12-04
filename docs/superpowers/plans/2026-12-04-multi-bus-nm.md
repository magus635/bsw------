# Multi-Bus Network Management Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Extend the communication workbench to support multi-bus network management: a generic `Nm` interface layer, `UdpNm` (Ethernet NM), and `EthSM` (Ethernet State Manager), enabling a single ECU to coordinate CAN + Ethernet network shutdown/wakeup through the standard AUTOSAR Nm coordination algorithm.

**Architecture:** Mirror the existing CanNm/CanSM pattern precisely — each bus-specific NM module gets its own service file (`udpnm.py`, `ethsm.py`) with the same CRUD + diagnostics shape as `cannm_gw.py`; a new `nm.py` handles the generic Nm interface layer (read-only: lists NmChannelConfig entries, checks refs, emits diagnostics). `service.py`'s `COMM_MODULES` grows to include the new modules; `list_channel_rows()` gains an Ethernet branch driven by `EthSMNetwork` containers; `collect_diagnostics()` gains three new `diags.extend(...)` calls at line 3278 following the existing lazy-import pattern.

**Tech Stack:** Python 3.9+; existing `EcucContainerValue` / `EcucModuleConfiguration` types; `CommunicationWorkbenchService` helper methods (`_cfg`, `_set_param`, `_set_ref`, `_append_ref`, `_check_editable`, `_mark_modified`, `_resolve_target_exists`, `_container_ref_path`, `_module_base_def`).

**Spec:** Conversation 2026-12-04; BSWMD files at:
- `D:\davinci\mcuapp\Components\Nm\BSWMD\Nm_bswmd.arxml`
- `D:\davinci\mcuapp\Components\UdpNm\BSWMD\UdpNm_bswmd.arxml`
- `D:\davinci\mcuapp\Components\EthSM\BSWMD\EthSM_bswmd.arxml`

## Global Constraints

- All timings stored internally in seconds (float); public API accepts and returns milliseconds — same `_ms_to_sec` / `_sec_to_ms` helpers as `cannm_gw.py`
- UdpNm NID/CBV position enum values: `UDPNM_PDU_BYTE_0`, `UDPNM_PDU_BYTE_1`, `UDPNM_PDU_OFF` (distinct from CAN's `CANNM_PDU_BYTE_0/1/OFF`)
- `EthSMNetwork.EthSMStackType` valid literals: `TcpIp` (default), `Avb` — from BSWMD
- `EthSMMainFunctionPeriod` valid range: 0.005–1.0 s (5–1000 ms) — from BSWMD `<MIN>0.005</MIN> <MAX>1</MAX>`
- `EthSMMaxNumRetry` valid range: 0–10 — from BSWMD
- UdpNm `NodeId` range: 0–255 — same as CanNm
- UdpNm `UserDataLength` range: 0–65535 — from BSWMD
- New modules appended to `COMM_MODULES` after `"EcuC"`: `"Nm"`, `"UdpNm"`, `"EthIf"`, `"EthSM"` — preserving existing priority ordering in `ANCHOR_PRIORITY`
- `EthSMComMNetworkHandleRef` and `EthSMEthIfControllerRef` are `ECUC-SYMBOLIC-NAME-REFERENCE-DEF` — use `dest_type="ECUC-SYMBOLIC-NAME-REFERENCE-DEF"` in `_set_ref` calls
- Diagnostic tab indices: UdpNm → `workbench_tab=7` (shares NM tab with CanNm); Nm → `workbench_tab=7`; EthSM → `workbench_tab=9` (new Ethernet SM tab)
- All new dataclasses in `models.py` follow field order: scalars → bool flags → list fields → `has_issue: bool = False` → `container_path: str = ""`

## Review Focus

- **UdpNm passive mode timing**: when `UdpNmPassiveModeEnabled=True`, `UdpNmMsgCycleTime` and `UdpNmMsgTimeoutTime` checks are skipped. Test added to Task 3: `test_udpnm_timing_passive_mode_skips_active_checks`.
- **EthSM Avb stack type**: when `EthSMStackType=Avb`, TcpIp mode isn't used — the network should aggregate without a broken-link diagnostic as long as refs resolve. Test added to Task 4: `test_ethsm_network_avb_no_broken_link`.
- **Nm channel with no resolvable BusNm module**: must surface a `NM_BROKEN_BUS_NM_REF` warning, not crash. Test added to Task 2: `test_nm_channel_missing_bus_nm_ref`.
- **Ethernet ComM channel with no EthSM match**: ComM channel with `ComMBusType=COMM_BUS_TYPE_ETH` and EthSM loaded but no matching `EthSMNetwork` → `CommChannelRow.has_broken_link=True`. Test added to Task 5: `test_eth_channel_no_ethsm_broken_link`.
- **UdpNm NID/CBV same-byte conflict**: `UdpNmPduNidPosition == UdpNmPduCbvPosition` when both non-OFF → `UDPNM_NID_CBV_CONFLICT`. Test added to Task 3: `test_udpnm_nid_cbv_conflict`.

---

## File Map

| File | Action | Responsibility |
|---|---|---|
| `autosar_configurator/core/communication/models.py` | Modify | Add `NmChannelRow`, `UdpNmGlobalConfigInfo`, `UdpNmChannelRow`, `EthSMGeneralInfo`, `EthSMNetworkRow` |
| `autosar_configurator/core/communication/nm.py` | Create | Nm generic interface: `list_nm_channel_rows`, `collect_nm_diagnostics` |
| `autosar_configurator/core/communication/udpnm.py` | Create | UdpNm full CRUD + diagnostics (mirrors `cannm_gw.py`) |
| `autosar_configurator/core/communication/ethsm.py` | Create | EthSM full CRUD + diagnostics |
| `autosar_configurator/core/communication/service.py` | Modify | Extend `COMM_MODULES`; Ethernet branch in `list_channel_rows()`; delegation methods; `collect_diagnostics()` wiring |
| `autosar_configurator/core/communication/__init__.py` | Modify | Export all new public symbols |
| `tests/core/test_communication_nm.py` | Create | Nm + shared import tests |
| `tests/core/test_communication_udpnm.py` | Create | UdpNm tests |
| `tests/core/test_communication_ethsm.py` | Create | EthSM + channel aggregation tests |

---

### Task 1: Data Models

**Files:**
- Modify: `autosar_configurator/core/communication/models.py`

**Interfaces:**
- Produces (exact signatures):

```python
@dataclass
class NmChannelRow:
    channel_name: str
    channel_id: Optional[int] = None
    bus_type: str = ""               # e.g. "NM_BUSNM_CANNM", "NM_BUSNM_UDPNM"
    comm_channel_name: str = ""
    comm_channel_ref: str = ""
    bus_nm_channel_name: str = ""    # resolved CanNm/UdpNm channel short_name
    passive_mode_enabled: bool = False
    has_broken_ref: bool = False
    has_issue: bool = False
    container_path: str = ""

@dataclass
class UdpNmGlobalConfigInfo:
    passive_mode_enabled: bool = False
    bus_sync_enabled: bool = False
    com_user_data_support: bool = False
    pn_eira_calc_enabled: bool = False
    pn_reset_time_ms: Optional[float] = None
    pn_eira_rx_pdu_name: str = ""
    pn_eira_rx_pdu_ref: str = ""
    container_path: str = ""

@dataclass
class UdpNmChannelRow:
    channel_name: str
    comm_channel_name: str = ""
    comm_channel_ref: str = ""
    comm_nm_variant: str = ""
    node_id: Optional[int] = None
    nid_position: str = "UDPNM_PDU_OFF"
    cbv_position: str = "UDPNM_PDU_OFF"
    timeout_time_ms: Optional[float] = None
    msg_cycle_time_ms: Optional[float] = None
    msg_cycle_offset_ms: Optional[float] = None
    msg_timeout_time_ms: Optional[float] = None
    repeat_message_time_ms: Optional[float] = None
    wait_bus_sleep_time_ms: Optional[float] = None
    immediate_nm_transmissions: Optional[int] = None
    immediate_nm_cycle_time_ms: Optional[float] = None
    user_data_length: Optional[int] = None
    active_wakeup_bit_enabled: bool = False
    pn_enabled: bool = False
    rx_pdu_names: List[str] = field(default_factory=list)
    rx_pdu_refs: List[str] = field(default_factory=list)
    rx_pdu_ids: List[Optional[int]] = field(default_factory=list)
    tx_pdu_name: str = ""
    tx_pdu_ref: str = ""
    tx_pdu_id: Optional[int] = None
    has_issue: bool = False
    container_path: str = ""

@dataclass
class EthSMGeneralInfo:
    main_function_period_ms: Optional[float] = None
    dev_error_detect: bool = True
    enable_ethif_api_timeout: bool = False
    loaded: bool = False
    container_path: str = ""

@dataclass
class EthSMNetworkRow:
    network_name: str
    comm_channel_name: str = ""
    comm_channel_ref: str = ""
    ethif_ctrl_name: str = ""
    ethif_ctrl_ref: str = ""
    stack_type: str = "TcpIp"
    confirmation_timeout_ms: Optional[float] = None
    max_num_retry: Optional[int] = None
    has_broken_link: bool = False
    container_path: str = ""
```

- [ ] **Step 1: Write failing import test**

```python
# tests/core/test_communication_nm.py  (new file)
from autosar_configurator.core.communication.models import (
    NmChannelRow, UdpNmGlobalConfigInfo, UdpNmChannelRow,
    EthSMGeneralInfo, EthSMNetworkRow,
)

def test_nm_channel_row_defaults():
    row = NmChannelRow(channel_name="NmCh_0")
    assert row.channel_id is None
    assert row.bus_type == ""
    assert row.has_broken_ref is False
    assert row.has_issue is False
    assert row.container_path == ""

def test_udpnm_channel_row_defaults():
    row = UdpNmChannelRow(channel_name="UdpNmCh_0")
    assert row.rx_pdu_names == []
    assert row.pn_enabled is False
    assert row.nid_position == "UDPNM_PDU_OFF"
    assert row.has_issue is False

def test_ethsm_network_row_defaults():
    row = EthSMNetworkRow(network_name="EthSMNet_0")
    assert row.stack_type == "TcpIp"
    assert row.has_broken_link is False
    assert row.confirmation_timeout_ms is None
```

- [ ] **Step 2: Run to verify FAIL**

Run: `python -m pytest tests/core/test_communication_nm.py -v`
Expected: `ImportError: cannot import name 'NmChannelRow'`

- [ ] **Step 3: Append five dataclasses to `models.py` after `ComMPncRow`**

Add all five `@dataclass` definitions exactly matching the Interfaces block. Ensure `from typing import List, Optional, Tuple, Any, Dict` import already covers `List`/`Optional` (it does — check line 4-5).

- [ ] **Step 4: Run to verify PASS**

Run: `python -m pytest tests/core/test_communication_nm.py -v`
Expected: 3 PASS

- [ ] **Step 5: Commit**

```bash
git add autosar_configurator/core/communication/models.py tests/core/test_communication_nm.py
git commit -m "feat(comm): add NmChannelRow, UdpNmChannelRow, EthSMNetworkRow dataclasses

Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>"
```

---

### Task 2: Nm Generic Interface Module

**Files:**
- Create: `autosar_configurator/core/communication/nm.py`
- Test: `tests/core/test_communication_nm.py` (append)

**Interfaces:**
- Consumes: `CommunicationWorkbenchService` (TYPE_CHECKING import), `NmChannelRow`, `CommDiagnostic`
- Produces:
  - `list_nm_channel_rows(svc: "CommunicationWorkbenchService") -> List[NmChannelRow]`
  - `collect_nm_diagnostics(svc: "CommunicationWorkbenchService") -> List[CommDiagnostic]`

AUTOSAR Nm container path: `NmConfig/NmChannelConfig`. Key parameters per channel:
- `NmChannelId` (int)
- `NmBusType` (enum, e.g. `NM_BUSNM_CANNM`, `NM_BUSNM_UDPNM`)
- `NmPassiveModeEnabled` (bool)
- Refs: `NmComMNetworkHandleRef` → ComM/Channel (symbolic name); vendor-specific bus-NM ref (various names depending on BSWMD)

- [ ] **Step 1: Append failing tests**

```python
# tests/core/test_communication_nm.py  (append)
from unittest.mock import MagicMock
from autosar_configurator.core.communication.nm import (
    list_nm_channel_rows, collect_nm_diagnostics,
)

def _make_nm_svc(nm_cfg=None, comm_cfg=None, cannm_cfg=None, udpnm_cfg=None):
    svc = MagicMock()
    cfg_map = {"Nm": nm_cfg, "ComM": comm_cfg, "CanNm": cannm_cfg, "UdpNm": udpnm_cfg}
    svc._cfg.side_effect = lambda n: cfg_map.get(n)
    svc._resolve_target_exists.return_value = True
    return svc

def test_list_nm_channel_rows_no_nm_module():
    svc = _make_nm_svc()
    assert list_nm_channel_rows(svc) == []

def test_collect_nm_diagnostics_no_module():
    svc = _make_nm_svc()
    assert collect_nm_diagnostics(svc) == []

def test_nm_channel_missing_bus_nm_ref():
    # Review Focus: Nm channel with UdpNm bus type but no resolved UdpNm ref → warning
    from autosar_configurator.core.model.configuration_model import EcucContainerValue
    ch = EcucContainerValue(
        short_name="NmChannel_ETH0",
        definition_ref="/AUTOSAR/EcucDefs/Nm/NmConfig/NmChannelConfig",
    )
    ch.set_parameter_value("NmBusType", "NM_BUSNM_UDPNM",
                            "/AUTOSAR/EcucDefs/Nm/NmConfig/NmChannelConfig/NmBusType")
    ch.set_parameter_value("NmChannelId", 1,
                            "/AUTOSAR/EcucDefs/Nm/NmConfig/NmChannelConfig/NmChannelId")
    nm_config = EcucContainerValue(
        short_name="NmConfig",
        definition_ref="/AUTOSAR/EcucDefs/Nm/NmConfig",
    )
    nm_config.add_sub_container(ch)
    nm_module = MagicMock()
    nm_module.containers = [nm_config]
    svc = _make_nm_svc(nm_cfg=nm_module)
    svc._resolve_target_exists.return_value = False
    diags = collect_nm_diagnostics(svc)
    assert any(d.code == "NM_BROKEN_BUS_NM_REF" for d in diags)
```

- [ ] **Step 2: Run to verify FAIL**

Run: `python -m pytest tests/core/test_communication_nm.py -k "nm_channel" -v`
Expected: `ModuleNotFoundError: No module named '...nm'`

- [ ] **Step 3: Create `nm.py`**

Structure (mirror `cannm_gw.py` module layout):

```python
"""Domain logic for the AUTOSAR Nm (generic Network Management Interface) module."""
from typing import TYPE_CHECKING, List, Optional
if TYPE_CHECKING:
    from .service import CommunicationWorkbenchService
from .models import NmChannelRow, CommDiagnostic
```

`list_nm_channel_rows(svc)`:
- Returns `[]` if `svc._cfg("Nm") is None`
- Import `_iter_containers_by_def`, `_param_int`, `_param_str`, `_param_bool`, `_ref_leaf`, `_ref_raw`, `_container_path`, `_ar_leaf` from `.service` inside function
- Walk containers looking for def-leaf `"NmChannelConfig"` (search recursively via `_iter_containers_by_def`)
- For each: read `NmChannelId`, `NmBusType`, `NmPassiveModeEnabled`, `NmComMNetworkHandleRef` ref → `comm_channel_name`
- Resolve bus-NM channel name: if `NmBusType` ends in `CANNM` check `CanNm` cfg for channel matching `NmBusNmChannelRef` leaf; if ends in `UDPNM` check `UdpNm` cfg. If ref absent or unresolved → `has_broken_ref=True`
- `has_issue = has_broken_ref or (comm NM variant is "NONE" for active channel)`

`collect_nm_diagnostics(svc)`:
- Returns `[]` if Nm not loaded
- For each `NmChannelConfig`: emit `NM_BROKEN_COMM_REF` (severity `"error"`) if `NmComMNetworkHandleRef` absent/unresolved; emit `NM_BROKEN_BUS_NM_REF` (severity `"warning"`) if bus-NM channel ref absent or target bus-NM module not loaded
- `workbench_tab=7`

- [ ] **Step 4: Run to verify PASS**

Run: `python -m pytest tests/core/test_communication_nm.py -v`
Expected: all PASS

- [ ] **Step 5: Commit**

```bash
git add autosar_configurator/core/communication/nm.py tests/core/test_communication_nm.py
git commit -m "feat(comm): add Nm generic interface list/diagnostics

Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>"
```

---

### Task 3: UdpNm Service Module

**Files:**
- Create: `autosar_configurator/core/communication/udpnm.py`
- Create: `tests/core/test_communication_udpnm.py`

**Interfaces:**
- Consumes: `CommunicationWorkbenchService`, `UdpNmGlobalConfigInfo`, `UdpNmChannelRow`, `CommDiagnostic`
- Produces:

```python
UDPNM_PDU_POSITIONS: Tuple[str, ...] = ("UDPNM_PDU_BYTE_0", "UDPNM_PDU_BYTE_1", "UDPNM_PDU_OFF")

def get_udpnm_global_config(svc) -> Optional[UdpNmGlobalConfigInfo]: ...
def update_udpnm_global_config(svc, *, passive_mode_enabled=None, pn_eira_calc_enabled=None,
                                pn_reset_time_ms=None, pn_eira_rx_pdu_ref=None) -> EcucContainerValue: ...
def list_udpnm_channel_rows(svc) -> List[UdpNmChannelRow]: ...
def add_udpnm_channel(svc, *, channel_name: str, comm_channel_ref: str = "",
                      node_id: int = 0, nid_position: str = "UDPNM_PDU_BYTE_0",
                      cbv_position: str = "UDPNM_PDU_BYTE_1",
                      timeout_time_ms: float = 1000.0, msg_cycle_time_ms: float = 100.0,
                      msg_cycle_offset_ms: float = 0.0, msg_timeout_time_ms: float = 60.0,
                      repeat_message_time_ms: float = 400.0, wait_bus_sleep_time_ms: float = 750.0,
                      immediate_nm_transmissions: int = 0, immediate_nm_cycle_time_ms=None,
                      user_data_length: int = 0, active_wakeup_bit_enabled: bool = False,
                      pn_enabled: bool = False, rx_pdu_ref: str = "",
                      tx_pdu_ref: str = "") -> EcucContainerValue: ...
def update_udpnm_channel(svc, channel_name: str, **kwargs) -> EcucContainerValue: ...
def delete_udpnm_channel(svc, channel_name: str) -> bool: ...
def collect_udpnm_diagnostics(svc) -> List[CommDiagnostic]: ...
```

UdpNm BSWMD structure: `UdpNmGlobalConfig` (1 container at top level) → `UdpNmChannelConfig` (sub-containers, 1..*) → `UdpNmRxPdu` (1..*) + `UdpNmTxPdu` (0..1).

- [ ] **Step 1: Write failing tests**

```python
# tests/core/test_communication_udpnm.py
import pytest
from unittest.mock import MagicMock
from autosar_configurator.core.communication.udpnm import (
    UDPNM_PDU_POSITIONS, get_udpnm_global_config, list_udpnm_channel_rows,
    collect_udpnm_diagnostics, add_udpnm_channel, delete_udpnm_channel,
    update_udpnm_channel,
)
from autosar_configurator.core.communication.models import UdpNmGlobalConfigInfo, UdpNmChannelRow

def _make_svc(udpnm_cfg=None, comm_cfg=None, ecuc_cfg=None):
    svc = MagicMock()
    svc._cfg.side_effect = lambda n: {"UdpNm": udpnm_cfg, "ComM": comm_cfg, "EcuC": ecuc_cfg}.get(n)
    svc._resolve_target_exists.return_value = True
    svc._module_base_def.return_value = "/MICROSAR/UdpNm"
    svc._ref_prefix.side_effect = lambda mod, path: f"/{mod}/{path}"
    return svc

def test_no_udpnm_module():
    svc = _make_svc()
    assert list_udpnm_channel_rows(svc) == []
    assert get_udpnm_global_config(svc) is None
    assert collect_udpnm_diagnostics(svc) == []

def test_udpnm_pdu_positions_constant():
    assert "UDPNM_PDU_BYTE_0" in UDPNM_PDU_POSITIONS
    assert "UDPNM_PDU_BYTE_1" in UDPNM_PDU_POSITIONS
    assert "UDPNM_PDU_OFF" in UDPNM_PDU_POSITIONS
    assert len(UDPNM_PDU_POSITIONS) == 3

def test_udpnm_timing_passive_mode_skips_active_checks():
    # Review Focus: passive mode — MsgCycleTime/MsgTimeoutTime not checked
    from autosar_configurator.core.model.configuration_model import EcucContainerValue
    global_c = EcucContainerValue(short_name="UdpNmGlobalConfig",
                                   definition_ref="/MICROSAR/UdpNm/UdpNmGlobalConfig")
    global_c.set_parameter_value("UdpNmPassiveModeEnabled", True,
                                   "/MICROSAR/UdpNm/UdpNmGlobalConfig/UdpNmPassiveModeEnabled")
    ch = EcucContainerValue(short_name="UdpNmChannel_0",
                             definition_ref="/MICROSAR/UdpNm/UdpNmGlobalConfig/UdpNmChannelConfig")
    ch.set_parameter_value("UdpNmTimeoutTime", 1.0, "/A/UdpNmTimeoutTime")
    ch.set_parameter_value("UdpNmWaitBusSleepTime", 0.75, "/A/UdpNmWaitBusSleepTime")
    # UdpNmMsgCycleTime intentionally not set — would be error in active mode
    global_c.add_sub_container(ch)
    udpnm_module = MagicMock()
    udpnm_module.containers = [global_c]
    svc = _make_svc(udpnm_cfg=udpnm_module)
    diags = collect_udpnm_diagnostics(svc)
    timing_errors = [d for d in diags if d.code == "UDPNM_TIMING_INVALID"]
    assert timing_errors == [], f"Unexpected timing errors in passive mode: {timing_errors}"

def test_udpnm_nid_cbv_conflict():
    # Review Focus: NID and CBV at same position → UDPNM_NID_CBV_CONFLICT
    from autosar_configurator.core.model.configuration_model import EcucContainerValue
    global_c = EcucContainerValue(short_name="UdpNmGlobalConfig",
                                   definition_ref="/MICROSAR/UdpNm/UdpNmGlobalConfig")
    global_c.set_parameter_value("UdpNmPassiveModeEnabled", False, "/A")
    ch = EcucContainerValue(short_name="UdpNmChannel_0",
                             definition_ref="/MICROSAR/UdpNm/UdpNmGlobalConfig/UdpNmChannelConfig")
    ch.set_parameter_value("UdpNmPduNidPosition", "UDPNM_PDU_BYTE_0", "/A")
    ch.set_parameter_value("UdpNmPduCbvPosition", "UDPNM_PDU_BYTE_0", "/A")
    global_c.add_sub_container(ch)
    udpnm_module = MagicMock()
    udpnm_module.containers = [global_c]
    svc = _make_svc(udpnm_cfg=udpnm_module)
    diags = collect_udpnm_diagnostics(svc)
    assert any(d.code == "UDPNM_NID_CBV_CONFLICT" for d in diags)

def test_add_udpnm_channel_missing_module_raises():
    svc = _make_svc()
    with pytest.raises(ValueError, match="UdpNm"):
        add_udpnm_channel(svc, channel_name="ch")

def test_add_udpnm_channel_invalid_position_raises():
    from autosar_configurator.core.model.configuration_model import EcucContainerValue
    global_c = EcucContainerValue(short_name="UdpNmGlobalConfig",
                                   definition_ref="/MICROSAR/UdpNm/UdpNmGlobalConfig")
    udpnm_module = MagicMock()
    udpnm_module.containers = [global_c]
    svc = _make_svc(udpnm_cfg=udpnm_module)
    with pytest.raises(ValueError, match="UdpNmPduNidPosition"):
        add_udpnm_channel(svc, channel_name="ch", nid_position="INVALID")

def test_delete_udpnm_channel_not_found():
    from autosar_configurator.core.model.configuration_model import EcucContainerValue
    global_c = EcucContainerValue(short_name="UdpNmGlobalConfig",
                                   definition_ref="/MICROSAR/UdpNm/UdpNmGlobalConfig")
    udpnm_module = MagicMock()
    udpnm_module.containers = [global_c]
    svc = _make_svc(udpnm_cfg=udpnm_module)
    assert delete_udpnm_channel(svc, "nonexistent") is False
```

- [ ] **Step 2: Run to verify FAIL**

Run: `python -m pytest tests/core/test_communication_udpnm.py -v`
Expected: `ModuleNotFoundError: No module named '...udpnm'`

- [ ] **Step 3: Create `udpnm.py`**

Structure mirrors `cannm_gw.py` exactly. Key implementation notes:

Module-level constants and helpers:
```python
UDPNM_PDU_POSITIONS: Tuple[str, ...] = ("UDPNM_PDU_BYTE_0", "UDPNM_PDU_BYTE_1", "UDPNM_PDU_OFF")
```
Copy `_ms_to_sec`, `_sec_to_ms`, `_param_bool` helpers verbatim from `cannm_gw.py` (they have no external dependencies). Import `_ar_leaf`, `_param_str`, `_param_int`, `_param_float`, `_iter_containers_by_def`, `_container_path`, `_ref_raw`, `_ref_leaf`, `_get_all_refs` from `.service` inside functions.

`get_udpnm_global_config(svc)`: reads `UdpNmGlobalConfig` container → `UdpNmGlobalConfigInfo`.

`update_udpnm_global_config(svc, *, passive_mode_enabled, pn_eira_calc_enabled, pn_reset_time_ms, pn_eira_rx_pdu_ref)`: same pattern as `update_cannm_global_config`.

`list_udpnm_channel_rows(svc)`:
- Find `UdpNmGlobalConfig` container then walk its `UdpNmChannelConfig` sub-containers
- For each: read NID/CBV positions, NodeId, all timing fields (sec → ms), pn_enabled, active_wakeup
- Collect `UdpNmRxPdu` sub-containers (1..*) → `rx_pdu_names/refs/ids`; find `UdpNmTxPdu` (0..1) → `tx_pdu_name/ref/id`
- `has_issue`: set from `collect_udpnm_diagnostics` path set (call `_collect_udpnm_diag_paths`)

`add_udpnm_channel(svc, *, channel_name, ...)`:
- Validate: `channel_name` non-empty, `nid_position`/`cbv_position` in `UDPNM_PDU_POSITIONS`, `node_id` 0–255, `user_data_length` 0–65535, all ms values ≥ 0
- Create `UdpNmChannelConfig` sub-container under `UdpNmGlobalConfig`
- Set all timing params (ms → sec), NID/CBV positions, NodeId, pn_enabled, active_wakeup
- If `comm_channel_ref` non-empty: `_set_ref("UdpNm", ch_c, "UdpNmComMNetworkHandleRef", ..., dest_type="ECUC-SYMBOLIC-NAME-REFERENCE-DEF")`
- If `rx_pdu_ref` non-empty: create `UdpNmRxPdu` sub, set `UdpNmRxPduId` (auto-increment), `UdpNmRxPduRef`
- If `tx_pdu_ref` non-empty: create `UdpNmTxPdu` sub, set `UdpNmTxConfirmationPduId` (auto-increment), `UdpNmTxPduRef`

`update_udpnm_channel(svc, channel_name, *, ...)`: atomic-validate-then-apply, same as `update_cannm_channel`.

`delete_udpnm_channel(svc, channel_name)`: removes `UdpNmChannelConfig` from `UdpNmGlobalConfig`.

`collect_udpnm_diagnostics(svc)`:
- Returns `[]` if UdpNm not loaded
- Read `UdpNmPassiveModeEnabled` from `UdpNmGlobalConfig`
- For each `UdpNmChannelConfig`:
  - **`UDPNM_NID_CBV_CONFLICT`**: same logic as `CANNM_NID_CBV_CONFLICT` but with `UDPNM_PDU_*` literals
  - **`UDPNM_TIMING_INVALID`**: sign checks for all timing fields; active-mode checks (`MsgCycleTime>0`, `MsgTimeoutTime<MsgCycleTime`, `TimeoutTime>MsgCycleTime`) skipped when `passive_mode_enabled=True`
  - **`UDPNM_BROKEN_REF`**: missing/unresolved `UdpNmComMNetworkHandleRef`, or missing `UdpNmRxPdu` containers, or broken `UdpNmRxPduRef`/`UdpNmTxPduRef`
  - **`UDPNM_COMM_VARIANT_MISMATCH`**: same logic as `CANNM_COMM_VARIANT_MISMATCH`
- `workbench_tab=7`

- [ ] **Step 4: Run to verify PASS**

Run: `python -m pytest tests/core/test_communication_udpnm.py -v`
Expected: all PASS

- [ ] **Step 5: Commit**

```bash
git add autosar_configurator/core/communication/udpnm.py tests/core/test_communication_udpnm.py
git commit -m "feat(comm): add UdpNm full CRUD and diagnostics

Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>"
```

---

### Task 4: EthSM Service Module

**Files:**
- Create: `autosar_configurator/core/communication/ethsm.py`
- Create: `tests/core/test_communication_ethsm.py`

**Interfaces:**
- Consumes: `CommunicationWorkbenchService`, `EthSMGeneralInfo`, `EthSMNetworkRow`, `CommDiagnostic`
- Produces:

```python
ETHSM_STACK_TYPES: Tuple[str, ...] = ("TcpIp", "Avb")

def get_ethsm_general(svc) -> Optional[EthSMGeneralInfo]: ...
def update_ethsm_general(svc, *, main_function_period_ms=None,
                          dev_error_detect=None,
                          enable_ethif_api_timeout=None) -> EcucContainerValue: ...
def list_ethsm_network_rows(svc) -> List[EthSMNetworkRow]: ...
def add_ethsm_network(svc, *, network_name: str, comm_channel_ref: str = "",
                       ethif_ctrl_ref: str = "", stack_type: str = "TcpIp",
                       confirmation_timeout_ms: float = 100.0,
                       max_num_retry: int = 0) -> EcucContainerValue: ...
def update_ethsm_network(svc, network_name: str, **kwargs) -> EcucContainerValue: ...
def delete_ethsm_network(svc, network_name: str) -> bool: ...
def collect_ethsm_diagnostics(svc) -> List[CommDiagnostic]: ...
```

EthSM BSWMD structure: `EthSMGeneral` (1, top-level) + `EthSMNetwork` (1..*, top-level) — both are direct containers of the module, not nested under each other.

- [ ] **Step 1: Write failing tests**

```python
# tests/core/test_communication_ethsm.py
import pytest
from unittest.mock import MagicMock
from autosar_configurator.core.communication.ethsm import (
    ETHSM_STACK_TYPES, get_ethsm_general, list_ethsm_network_rows,
    collect_ethsm_diagnostics, add_ethsm_network, delete_ethsm_network,
    update_ethsm_network, update_ethsm_general,
)
from autosar_configurator.core.communication.models import EthSMGeneralInfo, EthSMNetworkRow

def _make_svc(ethsm_cfg=None, comm_cfg=None, ethif_cfg=None):
    svc = MagicMock()
    svc._cfg.side_effect = lambda n: {"EthSM": ethsm_cfg, "ComM": comm_cfg, "EthIf": ethif_cfg}.get(n)
    svc._resolve_target_exists.return_value = True
    svc._module_base_def.return_value = "/MICROSAR/EthSM"
    return svc

def test_no_ethsm_module():
    svc = _make_svc()
    assert get_ethsm_general(svc) is None
    assert list_ethsm_network_rows(svc) == []
    assert collect_ethsm_diagnostics(svc) == []

def test_ethsm_stack_types_constant():
    assert "TcpIp" in ETHSM_STACK_TYPES
    assert "Avb" in ETHSM_STACK_TYPES
    assert len(ETHSM_STACK_TYPES) == 2

def test_ethsm_network_avb_no_broken_link():
    # Review Focus: Avb stack type with valid refs → no broken-link diagnostic
    from autosar_configurator.core.model.configuration_model import EcucContainerValue
    gen = EcucContainerValue(short_name="EthSMGeneral",
                              definition_ref="/MICROSAR/EthSM/EthSMGeneral")
    net = EcucContainerValue(short_name="EthSMNetwork_0",
                              definition_ref="/MICROSAR/EthSM/EthSMNetwork")
    net.set_parameter_value("EthSMStackType", "Avb",
                             "/MICROSAR/EthSM/EthSMNetwork/EthSMStackType")
    net.set_reference_value("EthSMComMNetworkHandleRef",
                             "/ActiveEcuC/ComM/ComMConfigSet/EthChannel_0",
                             "/MICROSAR/EthSM/EthSMNetwork/EthSMComMNetworkHandleRef",
                             dest_type="ECUC-SYMBOLIC-NAME-REFERENCE-DEF")
    net.set_reference_value("EthSMEthIfControllerRef",
                             "/ActiveEcuC/EthIf/EthIfConfigSet/EthIfCtrl_0",
                             "/MICROSAR/EthSM/EthSMNetwork/EthSMEthIfControllerRef",
                             dest_type="ECUC-SYMBOLIC-NAME-REFERENCE-DEF")
    ethsm_module = MagicMock()
    ethsm_module.containers = [gen, net]
    svc = _make_svc(ethsm_cfg=ethsm_module)
    svc._resolve_target_exists.return_value = True
    diags = collect_ethsm_diagnostics(svc)
    assert not any(d.code == "ETHSM_BROKEN_REF" for d in diags)

def test_ethsm_broken_comm_ref():
    from autosar_configurator.core.model.configuration_model import EcucContainerValue
    net = EcucContainerValue(short_name="Net_0",
                              definition_ref="/MICROSAR/EthSM/EthSMNetwork")
    # No ComM ref set
    ethsm_module = MagicMock()
    ethsm_module.containers = [net]
    comm_module = MagicMock()
    svc = _make_svc(ethsm_cfg=ethsm_module, comm_cfg=comm_module)
    svc._resolve_target_exists.return_value = False
    diags = collect_ethsm_diagnostics(svc)
    assert any(d.code == "ETHSM_BROKEN_REF" for d in diags)

def test_add_ethsm_network_invalid_stack_raises():
    ethsm_module = MagicMock()
    ethsm_module.containers = []
    svc = _make_svc(ethsm_cfg=ethsm_module)
    with pytest.raises(ValueError, match="EthSMStackType"):
        add_ethsm_network(svc, network_name="n", stack_type="INVALID")

def test_add_ethsm_network_invalid_max_retry_raises():
    ethsm_module = MagicMock()
    ethsm_module.containers = []
    svc = _make_svc(ethsm_cfg=ethsm_module)
    with pytest.raises(ValueError, match="EthSMMaxNumRetry"):
        add_ethsm_network(svc, network_name="n", max_num_retry=99)

def test_update_ethsm_general_period_out_of_range_raises():
    from autosar_configurator.core.model.configuration_model import EcucContainerValue
    gen = EcucContainerValue(short_name="EthSMGeneral",
                              definition_ref="/MICROSAR/EthSM/EthSMGeneral")
    ethsm_module = MagicMock()
    ethsm_module.containers = [gen]
    svc = _make_svc(ethsm_cfg=ethsm_module)
    with pytest.raises(ValueError, match="EthSMMainFunctionPeriod"):
        update_ethsm_general(svc, main_function_period_ms=2000.0)  # > 1000ms max

def test_delete_ethsm_network_not_found():
    ethsm_module = MagicMock()
    ethsm_module.containers = []
    svc = _make_svc(ethsm_cfg=ethsm_module)
    assert delete_ethsm_network(svc, "nonexistent") is False
```

- [ ] **Step 2: Run to verify FAIL**

Run: `python -m pytest tests/core/test_communication_ethsm.py -v`
Expected: `ModuleNotFoundError`

- [ ] **Step 3: Create `ethsm.py`**

```python
"""Domain logic for AUTOSAR EthSM (Ethernet State Manager) module."""
ETHSM_STACK_TYPES: Tuple[str, ...] = ("TcpIp", "Avb")
```

`get_ethsm_general(svc)`: reads `EthSMGeneral` container → `EthSMGeneralInfo(main_function_period_ms=..., dev_error_detect=..., enable_ethif_api_timeout=..., loaded=True, container_path=...)`.

`update_ethsm_general(svc, *, main_function_period_ms, dev_error_detect, enable_ethif_api_timeout)`:
- Validate: `main_function_period_ms` in range [5.0, 1000.0] if provided
- Find or create `EthSMGeneral`; set params via `_set_param`

`list_ethsm_network_rows(svc)`:
- Returns `[]` if EthSM not loaded
- Iterate top-level containers with def-leaf `"EthSMNetwork"`
- For each: read `EthSMStackType`, `EthSMConfirmationTimeout` (sec → ms), `EthSMMaxNumRetry`
- Resolve `EthSMComMNetworkHandleRef` leaf → `comm_channel_name`; `EthSMEthIfControllerRef` leaf → `ethif_ctrl_name`
- `has_broken_link`: True if `ComM` loaded and `EthSMComMNetworkHandleRef` absent/unresolved, OR `EthIf` loaded and `EthSMEthIfControllerRef` absent/unresolved

`add_ethsm_network(svc, *, network_name, comm_channel_ref="", ethif_ctrl_ref="", stack_type="TcpIp", confirmation_timeout_ms=100.0, max_num_retry=0)`:
- Validate: `stack_type in ETHSM_STACK_TYPES`, `network_name` non-empty, `max_num_retry` 0–10, `confirmation_timeout_ms > 0`
- Create `EthSMNetwork` container at module top level (use `cfg.add_container(net_c)`)
- Set `EthSMStackType`, `EthSMConfirmationTimeout` (ms → sec), `EthSMMaxNumRetry`
- If `comm_channel_ref`: `_set_ref(..., "EthSMComMNetworkHandleRef", ..., dest_type="ECUC-SYMBOLIC-NAME-REFERENCE-DEF")`
- If `ethif_ctrl_ref`: `_set_ref(..., "EthSMEthIfControllerRef", ..., dest_type="ECUC-SYMBOLIC-NAME-REFERENCE-DEF")`

`update_ethsm_network(svc, network_name, *, comm_channel_ref=None, ethif_ctrl_ref=None, stack_type=None, confirmation_timeout_ms=None, max_num_retry=None)`: find by short_name, validate, apply.

`delete_ethsm_network(svc, network_name)`: find `EthSMNetwork` container, `cfg.remove_container(net_c)` or `parent.remove_sub_container`, mark modified.

`collect_ethsm_diagnostics(svc)`:
- For each `EthSMNetwork`:
  - `ETHSM_BROKEN_REF` (error): missing/unresolved `EthSMComMNetworkHandleRef` when `ComM` loaded, or missing/unresolved `EthSMEthIfControllerRef` when `EthIf` loaded
  - `ETHSM_COMM_VARIANT_MISMATCH` (warning): `ComMNmVariant` on the referenced channel is `NONE` but `UdpNm` has a channel bound to same ComM channel
- `workbench_tab=9`

- [ ] **Step 4: Run to verify PASS**

Run: `python -m pytest tests/core/test_communication_ethsm.py -v`
Expected: all PASS

- [ ] **Step 5: Commit**

```bash
git add autosar_configurator/core/communication/ethsm.py tests/core/test_communication_ethsm.py
git commit -m "feat(comm): add EthSM full CRUD and diagnostics

Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>"
```

---

### Task 5: COMM_MODULES Extension and Ethernet Channel Aggregation

**Files:**
- Modify: `autosar_configurator/core/communication/service.py`
- Test: `tests/core/test_communication_ethsm.py` (append)

**Interfaces:**
- Consumes: `list_ethsm_network_rows` from `ethsm.py` (lazy import inside method)
- Produces:
  - Updated `COMM_MODULES` with `"Nm"`, `"UdpNm"`, `"EthIf"`, `"EthSM"` appended
  - `list_channel_rows()` returns `CommChannelRow` entries for Ethernet channels; Ethernet channels repurpose existing fields: `cansm_network_name` = EthSM network name, `canif_ctrl_name` = EthIf ctrl name, `trcv_channel_name` = EthTrcv if resolved; `bus_type` = `"COMM_BUS_TYPE_ETH"`

- [ ] **Step 1: Append failing tests**

```python
# tests/core/test_communication_ethsm.py (append)
from autosar_configurator.core.communication.service import COMM_MODULES

def test_comm_modules_includes_eth_stack():
    assert "Nm" in COMM_MODULES
    assert "UdpNm" in COMM_MODULES
    assert "EthIf" in COMM_MODULES
    assert "EthSM" in COMM_MODULES

def test_eth_channel_no_ethsm_broken_link():
    # Review Focus: ComM ETH channel with EthSM loaded but no matching EthSMNetwork → broken
    from unittest.mock import MagicMock, patch
    from autosar_configurator.core.model.configuration_model import EcucContainerValue
    from autosar_configurator.core.communication.service import CommunicationWorkbenchService

    comm_ch = EcucContainerValue(
        short_name="ComMChannel_ETH0",
        definition_ref="/ActiveEcuC/ComM/ComMConfigSet/ComMChannel",
    )
    comm_ch.set_parameter_value("ComMBusType", "COMM_BUS_TYPE_ETH",
                                 "/ActiveEcuC/ComM/ComMConfigSet/ComMChannel/ComMBusType")
    comm_ch.set_parameter_value("ComMChannelId", 0, "/A")
    comm_config_set = EcucContainerValue(
        short_name="ComMConfigSet",
        definition_ref="/ActiveEcuC/ComM/ComMConfigSet",
    )
    comm_config_set.add_sub_container(comm_ch)
    comm_module = MagicMock()
    comm_module.containers = [comm_config_set]

    # EthSM loaded but has zero EthSMNetwork containers
    ethsm_module = MagicMock()
    ethsm_module.containers = []  # no EthSMNetwork

    project = MagicMock()
    project.module_managers = {
        "ComM": MagicMock(configuration=comm_module),
        "EthSM": MagicMock(configuration=ethsm_module),
    }
    project.get_instance_by_path = MagicMock(return_value=None)
    project.project_type = MagicMock(name="VECTOR_DAVINCI")

    svc = CommunicationWorkbenchService(project)
    rows = svc.list_channel_rows()
    eth_rows = [r for r in rows if "ETH" in (r.bus_type or "").upper()]
    assert len(eth_rows) >= 1
    assert all(r.has_broken_link for r in eth_rows)
```

- [ ] **Step 2: Run to verify FAIL**

Run: `python -m pytest tests/core/test_communication_ethsm.py::test_comm_modules_includes_eth_stack tests/core/test_communication_ethsm.py::test_eth_channel_no_ethsm_broken_link -v`
Expected: `AssertionError` (`"Nm" not in COMM_MODULES`) and/or `eth_rows == []`

- [ ] **Step 3a: Extend `COMM_MODULES` in `service.py`**

Replace line:
```python
COMM_MODULES: Tuple[str, ...] = (
    "Can", "CanTrcv", "CanIf", "CanSM", "CanNm", "CanTp",
    "IpduM", "SecOC", "PduR", "Com", "ComM", "EcuC",
)
```
With:
```python
COMM_MODULES: Tuple[str, ...] = (
    "Can", "CanTrcv", "CanIf", "CanSM", "CanNm", "CanTp",
    "IpduM", "SecOC", "PduR", "Com", "ComM", "EcuC",
    "Nm", "UdpNm", "EthIf", "EthSM",
)
```

- [ ] **Step 3b: Add Ethernet branch to `list_channel_rows()` in `service.py`**

At the end of `list_channel_rows()`, before `return rows`, add:

```python
# Ethernet channels: driven by EthSMNetwork containers
from .ethsm import list_ethsm_network_rows  # lazy import avoids circular
ethsm_rows = list_ethsm_network_rows(self) if self._cfg("EthSM") is not None else []
used_eth_comm: Set[str] = {r.comm_channel_name for r in ethsm_rows if r.comm_channel_name}

for eth_row in ethsm_rows:
    comm_name = eth_row.comm_channel_name
    comm_id = _param_int(comm_channels.get(comm_name), "ComMChannelId")
    rows.append(CommChannelRow(
        channel_name=comm_name or eth_row.network_name,
        bus_type="COMM_BUS_TYPE_ETH",
        comm_channel_id=comm_id,
        nm_variant="-",
        cansm_network_name=eth_row.network_name,   # repurposed: EthSM network name
        canif_ctrl_name=eth_row.ethif_ctrl_name,    # repurposed: EthIf ctrl name
        can_controller_name="",
        hardware_channel="",
        has_broken_link=eth_row.has_broken_link,
        primary_container_path=eth_row.container_path,
    ))

# Orphan ETH ComM channels: ComMBusType=COMM_BUS_TYPE_ETH but no EthSMNetwork
for comm_name, comm_ch in sorted(comm_channels.items()):
    if comm_name in used_comm or comm_name in used_eth_comm:
        continue
    bus_type_raw = _param_str(comm_ch, "ComMBusType", "")
    if "ETH" not in bus_type_raw.upper():
        continue
    rows.append(CommChannelRow(
        channel_name=comm_name,
        bus_type=bus_type_raw or "COMM_BUS_TYPE_ETH",
        comm_channel_id=_param_int(comm_ch, "ComMChannelId"),
        has_broken_link=bool(self._cfg("EthSM") is not None),
        primary_container_path=_container_path("ComM", comm_ch),
    ))
```

Note: `comm_channels` and `used_comm` are already defined earlier in `list_channel_rows()`.

- [ ] **Step 4: Run to verify PASS**

Run: `python -m pytest tests/core/test_communication_ethsm.py -v`
Expected: all PASS

- [ ] **Step 5: Commit**

```bash
git add autosar_configurator/core/communication/service.py
git commit -m "feat(comm): extend COMM_MODULES and channel aggregation for Ethernet/UdpNm/Nm

Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>"
```

---

### Task 6: Exports, Diagnostics Wiring, and Delegation Methods

**Files:**
- Modify: `autosar_configurator/core/communication/__init__.py`
- Modify: `autosar_configurator/core/communication/service.py` (delegation methods + collect_diagnostics wiring)
- Test: `tests/core/test_communication_nm.py` (append), `tests/core/test_communication_udpnm.py` (append)

**Interfaces:**
- Consumes: all public symbols from `nm.py`, `udpnm.py`, `ethsm.py`
- Produces: all new symbols importable from `autosar_configurator.core.communication`; `collect_diagnostics()` includes UdpNm/EthSM/Nm findings; `CommunicationWorkbenchService` has delegation methods for all new module operations

- [ ] **Step 1: Append failing import test**

```python
# tests/core/test_communication_nm.py (append)
def test_all_new_symbols_importable():
    from autosar_configurator.core.communication import (
        list_nm_channel_rows, collect_nm_diagnostics,
        UDPNM_PDU_POSITIONS, get_udpnm_global_config, update_udpnm_global_config,
        list_udpnm_channel_rows, add_udpnm_channel, update_udpnm_channel,
        delete_udpnm_channel, collect_udpnm_diagnostics,
        ETHSM_STACK_TYPES, get_ethsm_general, update_ethsm_general,
        list_ethsm_network_rows, add_ethsm_network, update_ethsm_network,
        delete_ethsm_network, collect_ethsm_diagnostics,
        NmChannelRow, UdpNmGlobalConfigInfo, UdpNmChannelRow,
        EthSMGeneralInfo, EthSMNetworkRow,
    )
    assert callable(list_nm_channel_rows)
    assert callable(list_udpnm_channel_rows)
    assert callable(list_ethsm_network_rows)
    assert isinstance(UDPNM_PDU_POSITIONS, tuple)
    assert isinstance(ETHSM_STACK_TYPES, tuple)
```

```python
# tests/core/test_communication_udpnm.py (append)
def test_collect_diagnostics_includes_udpnm():
    # collect_diagnostics() on a project with misconfigured UdpNm emits UDPNM_* findings
    from unittest.mock import MagicMock
    from autosar_configurator.core.model.configuration_model import EcucContainerValue
    from autosar_configurator.core.communication.service import CommunicationWorkbenchService

    global_c = EcucContainerValue(short_name="UdpNmGlobalConfig",
                                   definition_ref="/MICROSAR/UdpNm/UdpNmGlobalConfig")
    global_c.set_parameter_value("UdpNmPassiveModeEnabled", False, "/A")
    ch = EcucContainerValue(short_name="UdpNmChannel_0",
                             definition_ref="/MICROSAR/UdpNm/UdpNmGlobalConfig/UdpNmChannelConfig")
    # No ComM ref → UDPNM_BROKEN_REF expected
    global_c.add_sub_container(ch)
    udpnm_module = MagicMock()
    udpnm_module.containers = [global_c]

    project = MagicMock()
    project.module_managers = {"UdpNm": MagicMock(configuration=udpnm_module)}
    project.get_instance_by_path = MagicMock(return_value=None)

    svc = CommunicationWorkbenchService(project)
    diags = svc.collect_diagnostics()
    assert any(d.code.startswith("UDPNM_") for d in diags)
```

- [ ] **Step 2: Run to verify FAIL**

Run: `python -m pytest tests/core/test_communication_nm.py::test_all_new_symbols_importable -v`
Expected: `ImportError`

- [ ] **Step 3: Update `__init__.py`**

Add imports from each new module and extend `__all__`. New import blocks to add:

```python
from .nm import list_nm_channel_rows, collect_nm_diagnostics
from .udpnm import (
    UDPNM_PDU_POSITIONS,
    get_udpnm_global_config, update_udpnm_global_config,
    list_udpnm_channel_rows, add_udpnm_channel, update_udpnm_channel,
    delete_udpnm_channel, collect_udpnm_diagnostics,
)
from .ethsm import (
    ETHSM_STACK_TYPES,
    get_ethsm_general, update_ethsm_general,
    list_ethsm_network_rows, add_ethsm_network, update_ethsm_network,
    delete_ethsm_network, collect_ethsm_diagnostics,
)
```

Add corresponding entries to `models.py` import block and `__all__` list in `__init__.py`.

- [ ] **Step 4: Wire new diagnostics into `collect_diagnostics()` in `service.py`**

At `service.py:3268`, after the existing imports and `diags.extend(...)` calls, add three lines following the same pattern:

```python
from .udpnm import collect_udpnm_diagnostics
from .ethsm import collect_ethsm_diagnostics
from .nm import collect_nm_diagnostics
diags.extend(collect_udpnm_diagnostics(self))
diags.extend(collect_ethsm_diagnostics(self))
diags.extend(collect_nm_diagnostics(self))
```

Insert before `return diags` at line 3280.

- [ ] **Step 5: Add delegation methods to `CommunicationWorkbenchService`**

Verify that existing CanNm operations are exposed via thin delegation methods on the class (e.g. `self.list_cannm_channel_rows()` calls `list_cannm_channel_rows(self)` from `cannm_gw.py`). Add equivalent delegation methods for all new module functions using the same pattern. Grep for `"def list_cannm_channel_rows"` in `service.py` to confirm the pattern before implementing.

- [ ] **Step 6: Run all new tests**

Run: `python -m pytest tests/core/test_communication_nm.py tests/core/test_communication_udpnm.py tests/core/test_communication_ethsm.py -v`
Expected: all PASS

- [ ] **Step 7: Run existing communication tests for regressions**

Run: `python -m pytest tests/core/test_communication_service.py tests/core/test_communication_cannm_gw.py tests/core/test_communication_ipdum_secoc.py -q`
Expected: all PASS, no regressions

- [ ] **Step 8: Commit**

```bash
git add autosar_configurator/core/communication/__init__.py autosar_configurator/core/communication/service.py
git commit -m "feat(comm): wire Nm/UdpNm/EthSM into exports, collect_diagnostics, and delegation methods

Co-Authored-By: Claude Sonnet 4.6 <noreply@anthropic.com>"
```

---

## Self-Review Notes

**Spec coverage:** Nm ✅ T2 | UdpNm full CRUD ✅ T3 | EthSM full CRUD ✅ T4 | COMM_MODULES extension ✅ T5 | Ethernet channel aggregation ✅ T5 | Diagnostics integration ✅ T6 | Exports ✅ T6

**Type consistency:** `NmChannelRow.channel_name: str` → used as first positional arg in T2 tests ✅. `UdpNmChannelRow` field names match `list_udpnm_channel_rows` return type ✅. `EthSMNetworkRow.stack_type` default `"TcpIp"` matches BSWMD and test ✅. `UDPNM_PDU_POSITIONS` referenced by exact string values in T3 validation ✅.

**Step 3b field repurposing:** `CommChannelRow.cansm_network_name` holds EthSM network name for Ethernet rows — `bus_type == "COMM_BUS_TYPE_ETH"` discriminates the semantic. No `CommChannelRow` schema change required.

**Task 5 `comm_channels`/`used_comm` availability:** both are defined early in `list_channel_rows()` (line ~455 and ~484) and are in scope at the insertion point at the end of the function ✅.

**Delegation methods (Task 6 Step 5):** grep `service.py` for `cannm_gw` to find delegation pattern before writing — avoids implementing something that may already be done differently (e.g. direct mixin vs. thin wrapper).
