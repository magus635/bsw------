"""The capacity rules must report which object holds the maximum value."""

from tests.core.test_pdu_capacity_rules import _make_project, _run
from autosar_configurator.core.rules.pdu_capacity_rules import (
    PduIdTypeValidationRule,
    PduLengthTypeValidationRule,
)


def test_length_culprit_points_at_largest_pdu():
    proj, _ = _make_project(pdu_len="UINT8", lengths=[8, 400, 16])
    message = _run(proj, PduLengthTypeValidationRule).messages[0]
    assert message.culprit_path == "/EcuC/EcucPduCollection/Pdu_1.PduLength"
    assert "source=/EcuC/EcucPduCollection/Pdu_1.PduLength" in message.details


def test_length_improvement_also_has_culprit():
    proj, _ = _make_project(pdu_len="UINT16", lengths=[8, 4])
    message = _run(proj, PduLengthTypeValidationRule).messages[0]
    assert message.culprit_path == "/EcuC/EcucPduCollection/Pdu_0.PduLength"


def test_handle_culprit_points_at_largest_handle():
    proj, _ = _make_project(pdu_id="UINT8", handles=[10, 300])
    message = _run(proj, PduIdTypeValidationRule).messages[0]
    assert message.culprit_path.endswith("CanIfRxPduCfg_1.CanIfRxPduId")


def test_no_finding_means_no_culprit():
    proj, _ = _make_project(pdu_len="UINT8", lengths=[8])
    assert _run(proj, PduLengthTypeValidationRule).messages == []

