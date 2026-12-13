"""Tests for the Nm generic interface and multi-bus NM data models."""

from unittest.mock import MagicMock

from autosar_configurator.core.communication.models import (
    CommDiagnostic,
    EthSMGeneralInfo,
    EthSMNetworkRow,
    NmChannelRow,
    UdpNmChannelRow,
    UdpNmGlobalConfigInfo,
)


def test_nm_channel_row_defaults():
    row = NmChannelRow(channel_name="NmCh_0")
    assert row.channel_id is None
    assert row.bus_type == ""
    assert row.has_broken_ref is False
    assert row.has_issue is False
    assert row.container_path == ""


def test_udpnm_global_config_info_defaults():
    info = UdpNmGlobalConfigInfo()
    assert info.passive_mode_enabled is False
    assert info.pn_reset_time_ms is None
    assert info.pn_eira_rx_pdu_name == ""
    assert info.container_path == ""


def test_udpnm_channel_row_defaults():
    row = UdpNmChannelRow(channel_name="UdpNmCh_0")
    assert row.rx_pdu_names == []
    assert row.pn_enabled is False
    assert row.nid_position == "UDPNM_PDU_OFF"
    assert row.has_issue is False


def test_ethsm_general_info_defaults():
    info = EthSMGeneralInfo()
    assert info.main_function_period_ms is None
    assert info.dev_error_detect is True
    assert info.loaded is False


def test_ethsm_network_row_defaults():
    row = EthSMNetworkRow(network_name="EthSMNet_0")
    assert row.stack_type == "TcpIp"
    assert row.has_broken_link is False
    assert row.confirmation_timeout_ms is None
    assert row.max_num_retry is None


# ---------------------------------------------------------------------------
# Nm tests
# ---------------------------------------------------------------------------

def test_list_nm_channel_rows_reads_ecuc_channels():
    from autosar_configurator.core.communication.nm import list_nm_channel_rows
    from autosar_configurator.core.model.configuration_model import (
        EcucContainerValue,
        EcucModuleConfiguration,
        EcucParameterValue,
        EcucReferenceValue,
    )

    ch = EcucContainerValue(
        short_name="NmCh_CAN",
        definition_ref="/AUTOSAR/EcucDefs/Nm/NmChannelConfig",
        parameter_values={
            "NmChannelId": EcucParameterValue(
                definition_ref="/AUTOSAR/EcucDefs/Nm/NmChannelConfig/NmChannelId",
                value=1,
            )
        },
        reference_values={
            "NmChannelBusNmRef": EcucReferenceValue(
                definition_ref="/AUTOSAR/EcucDefs/Nm/NmChannelConfig/NmChannelBusNmRef",
                value_ref="/CanNm/CanNmGlobalConfig",
            )
        },
    )
    nm_cfg = EcucModuleConfiguration(
        short_name="Nm",
        definition_ref="/AUTOSAR/EcucDefs/Nm",
        containers=[ch],
    )
    svc = MagicMock()
    svc._cfg.return_value = nm_cfg

    rows = list_nm_channel_rows(svc)

    assert len(rows) == 1
    assert rows[0].channel_name == "NmCh_CAN"
    assert rows[0].channel_id == 1
    assert rows[0].bus_type == "CAN"


def test_collect_nm_diagnostics_detects_broken_references():
    from autosar_configurator.core.communication.nm import collect_nm_diagnostics
    from autosar_configurator.core.model.configuration_model import (
        EcucContainerValue,
        EcucModuleConfiguration,
    )

    ch = EcucContainerValue(
        short_name="NmCh_Broken",
        definition_ref="/AUTOSAR/EcucDefs/Nm/NmChannelConfig",
    )
    nm_cfg = EcucModuleConfiguration(
        short_name="Nm",
        definition_ref="/AUTOSAR/EcucDefs/Nm",
        containers=[ch],
    )
    svc = MagicMock()
    svc._cfg.return_value = nm_cfg

    diags = collect_nm_diagnostics(svc)

    assert len(diags) > 0
    assert any("NmCh_Broken" in d.message for d in diags)
    assert any(d.code == "NM_CHANNEL_BROKEN_REF" for d in diags)


# ---------------------------------------------------------------------------
# UdpNm tests
# ---------------------------------------------------------------------------

def test_get_udpnm_global_config_no_module():
    from autosar_configurator.core.communication.udpnm import get_udpnm_global_config

    svc = MagicMock()
    svc._cfg.return_value = None
    assert get_udpnm_global_config(svc) is None


def test_list_udpnm_channel_rows_no_module():
    from autosar_configurator.core.communication.udpnm import list_udpnm_channel_rows

    svc = MagicMock()
    svc._cfg.return_value = None
    assert list_udpnm_channel_rows(svc) == []


def test_collect_udpnm_diagnostics_no_module():
    from autosar_configurator.core.communication.udpnm import collect_udpnm_diagnostics

    svc = MagicMock()
    svc._cfg.return_value = None
    assert collect_udpnm_diagnostics(svc) == []


# ---------------------------------------------------------------------------
# EthSM tests
# ---------------------------------------------------------------------------

def test_get_ethsm_general_no_module():
    from autosar_configurator.core.communication.ethsm import get_ethsm_general

    svc = MagicMock()
    svc._cfg.return_value = None
    assert get_ethsm_general(svc) is None


def test_list_ethsm_network_rows_no_module():
    from autosar_configurator.core.communication.ethsm import list_ethsm_network_rows

    svc = MagicMock()
    svc._cfg.return_value = None
    assert list_ethsm_network_rows(svc) == []


def test_collect_ethsm_diagnostics_no_module():
    from autosar_configurator.core.communication.ethsm import collect_ethsm_diagnostics

    svc = MagicMock()
    svc._cfg.return_value = None
    assert collect_ethsm_diagnostics(svc) == []
