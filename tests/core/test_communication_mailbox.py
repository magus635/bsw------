"""Unit tests for the Can mailbox/filter/polling-period derivation engine."""

from pathlib import Path
from textwrap import dedent

import pytest

from autosar_configurator.core.communication import (
    apply_can_mailbox_sync,
    plan_can_mailbox_sync,
)
from autosar_configurator.core.config_manager import PreLockedError
from autosar_configurator.core.model.configuration_model import EcucContainerValue

# Reuse the synthetic 8-module project builder (EB-style /ActiveEcuC paths).
from tests.core.test_communication_service import build_synthetic_comm_project


def _iter_def(cfg, leaf):
    """Depth-first iterate containers whose definition_ref ends with ``leaf``."""
    out = []
    def walk(c):
        if (c.definition_ref or "").rstrip("/").rsplit("/", 1)[-1] == leaf:
            out.append(c)
        for sub in getattr(c, "sub_containers", []) or []:
            walk(sub)
    for top in getattr(cfg, "containers", []) or []:
        walk(top)
    return out


def test_mailbox_plan_derives_rx_tx_and_filter(tmp_path):
    project, mods = build_synthetic_comm_project(tmp_path)
    plan = plan_can_mailbox_sync(project)

    assert plan.missing_modules == []
    assert plan.controller_count == 1

    kinds = {i.kind for i in plan.items}
    assert "CAN_HARDWARE_OBJECT_TX" in kinds
    assert "CAN_HARDWARE_OBJECT_RX" in kinds
    assert "CAN_HW_FILTER" in kinds

    tx = next(i for i in plan.items if i.kind == "CAN_HARDWARE_OBJECT_TX")
    assert tx.action == "create"
    assert tx.controller_name == "CanController_0"
    assert tx.object_type == "TRANSMIT"
    assert tx.handle_name == "CanIfHthCfg_0"

    rx = next(i for i in plan.items if i.kind == "CAN_HARDWARE_OBJECT_RX")
    assert rx.object_type == "RECEIVE"
    assert rx.handle_name == "CanIfHrhCfg_0"

    flt = next(i for i in plan.items if i.kind == "CAN_HW_FILTER")
    assert flt.action == "create"
    assert flt.can_id == 0x224
    assert flt.can_id_hex == "0x224"


def test_mailbox_apply_creates_objects_and_replan_is_unchanged(tmp_path):
    project, mods = build_synthetic_comm_project(tmp_path)
    plan = plan_can_mailbox_sync(project)
    res = apply_can_mailbox_sync(project, plan)

    assert res.created_hardware_objects == 2
    assert res.created_hw_filters == 1
    assert res.skipped_locked == []

    hohs = _iter_def(mods["Can"], "CanHardwareObject")
    assert {h.short_name for h in hohs} == {"CanIfHthCfg_0_Hoh", "CanIfHrhCfg_0_Hoh"}
    flts = _iter_def(mods["Can"], "CanHwFilter")
    assert len(flts) == 1
    assert flts[0].short_name == "CanIfHrhCfg_0_Flt"
    # Filter code/mask derived from CAN ID 0x224.
    f0 = flts[0]
    assert (f0.parameter_values.get("CanHwFilterCode").value) == 0x224

    # Re-plan: all unchanged.
    plan2 = plan_can_mailbox_sync(project)
    assert all(i.action == "unchanged" for i in plan2.items)
    assert not [i for i in plan2.items if i.action == "create"]


def test_mailbox_missing_modules_is_empty(tmp_path):
    project, mods = build_synthetic_comm_project(tmp_path)
    # Only Can loaded, no CanIf -> skip.
    del mods["CanIf"]
    project.module_managers.pop("CanIf", None)
    plan = plan_can_mailbox_sync(project)
    assert "CanIf" in plan.missing_modules
    assert plan.items == []


def test_mailbox_pre_locked_is_skipped(tmp_path, monkeypatch):
    project, mods = build_synthetic_comm_project(tmp_path)
    can_mgr = project.module_managers["Can"]
    plan = plan_can_mailbox_sync(project)
    monkeypatch.setattr(
        can_mgr, "check_editable",
        lambda *_a, **_k: (_ for _ in ()).throw(PreLockedError("Can locked")),
    )
    res = apply_can_mailbox_sync(project, plan)
    assert res.skipped_locked
    assert res.created_hardware_objects == 0


def test_mailbox_polling_mode_derives_rw_period_ref(tmp_path):
    """POLLING controllers must get CanMainFunctionRWPeriodRef + a RWPeriods container."""
    project, mods = build_synthetic_comm_project(tmp_path)
    can_cfg = mods["Can"]
    ctrl = next(
        c for c in _iter_def(can_cfg, "CanController")
        if c.short_name == "CanController_0"
    )
    # Switch both directions to POLLING (fixture defaults to INTERRUPT, so the
    # default-path tests never exercise the polling branch).
    ctrl.set_parameter_value("CanRxProcessing", "POLLING", f"{ctrl.definition_ref}/CanRxProcessing")
    ctrl.set_parameter_value("CanTxProcessing", "POLLING", f"{ctrl.definition_ref}/CanTxProcessing")

    plan = plan_can_mailbox_sync(project)
    period_items = [i for i in plan.items if i.kind == "CAN_MAINFUNCTION_PERIOD_REF"]
    assert len(period_items) == 2
    assert all(i.action == "create" for i in period_items)

    res = apply_can_mailbox_sync(project, plan)
    assert res.created_hardware_objects == 2
    assert getattr(res, "set_polling_period_refs", 0) == 2
    assert res.skipped_locked == []

    # A CanMainFunctionRWPeriods container was created under CanGeneral.
    rw_periods = _iter_def(can_cfg, "CanMainFunctionRWPeriods")
    assert len(rw_periods) == 1

    # Every hardware object now carries UsesPolling=True and the period reference.
    hohs = {h.short_name: h for h in _iter_def(can_cfg, "CanHardwareObject")}
    assert set(hohs) == {"CanIfHthCfg_0_Hoh", "CanIfHrhCfg_0_Hoh"}
    for h in hohs.values():
        pv = h.parameter_values
        assert pv["CanHardwareObjectUsesPolling"].value is True
        rv = h.reference_values
        assert "CanMainFunctionRWPeriodRef" in rv
        assert rv["CanMainFunctionRWPeriodRef"].value_ref.endswith(
            "CanGeneral/CanMainFunctionRWPeriods"
        )

    # Re-plan is idempotent in polling mode too.
    plan2 = plan_can_mailbox_sync(project)
    assert all(i.action == "unchanged" for i in plan2.items)