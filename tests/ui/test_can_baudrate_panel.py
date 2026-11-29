"""UI tests for DaVinciConfigPanel CAN baudrate calculator integration and clock lookup."""

from pathlib import Path

from PySide6.QtWidgets import QDoubleSpinBox, QMessageBox, QSpinBox, QToolButton

from autosar_configurator.core.model.configuration_model import EcucContainerValue
from autosar_configurator.core.model.definition_model import (
    EcucContainerDef,
    EcucModuleDef,
    EcucParameterDef,
    EcucParameterType,
    EcucReferenceDef,
)
from autosar_configurator.core.workspace_manager import WorkspaceManager
from autosar_configurator.ui.widgets.davinci_config_panel import DaVinciConfigPanel


def _build_can_mcu_project(tmp_path: Path, *, resolve_refs: bool = True):
    proj_dir = tmp_path / "can_panel_proj"
    proj_dir.mkdir(parents=True, exist_ok=True)
    ws = WorkspaceManager()
    project = ws.create_project("CanPanelProj", proj_dir / "CanPanelProj.dpa", format_version=8)

    # MCU module definition & CAN_CLK @ 40 MHz
    mcu_def = EcucModuleDef("Mcu", definition_ref="/THA6_AS440_FuSa/Mcu")
    mcu_cfg_def = EcucContainerDef("McuModuleConfiguration", definition_ref="/THA6_AS440_FuSa/Mcu/McuModuleConfiguration")
    clk_set_def = EcucContainerDef("McuClockSettingConfig", definition_ref=f"{mcu_cfg_def.definition_ref}/McuClockSettingConfig")
    clk_pt_def = EcucContainerDef("McuClockReferencePoint", definition_ref=f"{clk_set_def.definition_ref}/McuClockReferencePoint")
    clk_pt_def.add_parameter(EcucParameterDef(
        "McuClockReferencePointFrequency", EcucParameterType.FLOAT,
        definition_ref=f"{clk_pt_def.definition_ref}/McuClockReferencePointFrequency",
        min_value=0.0, max_value=400_000_000.0,
    ))
    clk_set_def.add_sub_container(clk_pt_def)
    mcu_cfg_def.add_sub_container(clk_set_def)
    mcu_def.add_container(mcu_cfg_def)
    mcu_mgr = project.add_module(mcu_def, proj_dir / "Config" / "Mcu.arxml")

    mcu_cfg = EcucContainerValue("McuModuleConfiguration", definition_ref=mcu_cfg_def.definition_ref)
    clk_set = EcucContainerValue("McuClockSettingConfig_0", definition_ref=clk_set_def.definition_ref)
    can_clk = EcucContainerValue("CAN_CLK", definition_ref=clk_pt_def.definition_ref)
    can_clk.set_parameter_value(
        "McuClockReferencePointFrequency", 40_000_000, f"{clk_pt_def.definition_ref}/McuClockReferencePointFrequency"
    )
    clk_set.add_sub_container(can_clk)
    mcu_cfg.add_sub_container(clk_set)
    mcu_mgr.configuration.add_container(mcu_cfg)

    # CAN module definition (Controller -> BaudrateConfig -> FdBaudrateConfig)
    can_def = EcucModuleDef("Can", definition_ref="/THA6_AS440_FuSa/Can")
    can_set_def = EcucContainerDef("CanConfigSet", definition_ref="/THA6_AS440_FuSa/Can/CanConfigSet")
    ctrl_def = EcucContainerDef("CanController", definition_ref=f"{can_set_def.definition_ref}/CanController")
    ctrl_def.add_reference(EcucReferenceDef(
        "CanCpuClockRef", definition_ref=f"{ctrl_def.definition_ref}/CanCpuClockRef",
        destination_ref=clk_pt_def.definition_ref,
    ))

    nom_def = EcucContainerDef("CanControllerBaudrateConfig", definition_ref=f"{ctrl_def.definition_ref}/CanControllerBaudrateConfig")
    nom_def.add_parameter(EcucParameterDef(
        "CanControllerBaudRate", EcucParameterType.FLOAT,
        definition_ref=f"{nom_def.definition_ref}/CanControllerBaudRate",
        min_value=10.0, max_value=1000.0,
    ))
    for pname, mx in (
        ("CanControllerPRESDIV", 511),
        ("CanControllerPropSeg", 255),
        ("CanControllerSeg1", 255),
        ("CanControllerSeg2", 127),
        ("CanControllerSyncJumpWidth", 127),
    ):
        nom_def.add_parameter(EcucParameterDef(
            pname, EcucParameterType.INTEGER,
            definition_ref=f"{nom_def.definition_ref}/{pname}",
            min_value=0, max_value=mx,
        ))

    fd_def = EcucContainerDef("CanControllerFdBaudrateConfig", definition_ref=f"{nom_def.definition_ref}/CanControllerFdBaudrateConfig")
    fd_def.add_parameter(EcucParameterDef(
        "CanControllerFdBaudRate", EcucParameterType.FLOAT,
        definition_ref=f"{fd_def.definition_ref}/CanControllerFdBaudRate",
        min_value=0.0, max_value=8000.0,
    ))
    for pname, mx in (
        ("CanControllerFdBaudRatePRESDIV", 31),
        ("CanControllerPropSeg", 31),
        ("CanControllerSeg1", 31),
        ("CanControllerSeg2", 15),
        ("CanControllerSyncJumpWidth", 15),
    ):
        fd_def.add_parameter(EcucParameterDef(
            pname, EcucParameterType.INTEGER,
            definition_ref=f"{fd_def.definition_ref}/{pname}",
            min_value=0, max_value=mx,
        ))

    nom_def.add_sub_container(fd_def)
    ctrl_def.add_sub_container(nom_def)
    can_set_def.add_sub_container(ctrl_def)
    can_def.add_container(can_set_def)
    can_mgr = project.add_module(can_def, proj_dir / "Config" / "Can.arxml")

    can_set = EcucContainerValue("CanConfigSet", definition_ref=can_set_def.definition_ref)
    ctrl = EcucContainerValue("CanController_0", definition_ref=ctrl_def.definition_ref)
    ctrl.set_reference_value(
        "CanCpuClockRef",
        "/Mcu/McuModuleConfiguration/McuClockSettingConfig_0/CAN_CLK",
        f"{ctrl_def.definition_ref}/CanCpuClockRef",
    )
    nom = EcucContainerValue("CanControllerBaudrateConfig_0", definition_ref=nom_def.definition_ref)
    fd = EcucContainerValue("CanControllerFdBaudrateConfig", definition_ref=fd_def.definition_ref)
    fd.set_parameter_value("CanControllerFdBaudRate", 2000.0, f"{fd_def.definition_ref}/CanControllerFdBaudRate")

    nom.add_sub_container(fd)
    ctrl.add_sub_container(nom)
    can_set.add_sub_container(ctrl)
    can_mgr.configuration.add_container(can_set)

    if resolve_refs:
        project.resolve_all_references(force=True)

    return project, can_mgr, ctrl, nom, nom_def, fd, fd_def


def _find_table_editor(panel: DaVinciConfigPanel, param_name: str):
    for row in range(panel.params_table.rowCount()):
        item = panel.params_table.item(row, 0)
        if item and (item.data(0x0100) or item.text()) == param_name:  # Qt.UserRole == 0x0100
            return panel.params_table.cellWidget(row, 1)
    return None


def test_fd_baudrate_calculator_walks_ancestors_for_can_clock(qtbot, tmp_path, monkeypatch):
    project, can_mgr, _ctrl, nom, nom_def, fd, fd_def = _build_can_mcu_project(tmp_path, resolve_refs=True)

    panel = DaVinciConfigPanel()
    qtbot.addWidget(panel)

    # Nominal level still finds CanCpuClockRef on parent CanController
    panel.show_instance(nom, nom_def, can_mgr, project)
    assert panel._get_can_clock_frequency() == 40_000_000

    # Grandchild FD level walks ancestors up to CanController (no 80MHz fallback!)
    panel.show_instance(fd, fd_def, can_mgr, project)
    assert panel._get_can_clock_frequency() == 40_000_000

    info_titles = []
    monkeypatch.setattr(QMessageBox, "information", lambda _p, title, _msg: info_titles.append(title))
    emitted = []
    panel.parameter_changed.connect(lambda _inst, name, val: emitted.append((name, val)))

    fd_editor = _find_table_editor(panel, "CanControllerFdBaudRate")
    assert fd_editor is not None
    calc_btn = fd_editor.findChild(QToolButton)
    assert calc_btn is not None
    calc_btn.click()

    assert info_titles == ["✅ 计算完成"]
    changed_map = {name: val for name, val in emitted}
    assert set(changed_map.keys()) == {
        "CanControllerFdBaudRatePRESDIV",
        "CanControllerPropSeg",
        "CanControllerSeg1",
        "CanControllerSeg2",
        "CanControllerSyncJumpWidth",
    }
    # 40 MHz / ((PRESDIV+1) * (PropSeg+Seg1+Seg2+3)) must equal 2 Mbps
    tq = changed_map["CanControllerPropSeg"] + changed_map["CanControllerSeg1"] + changed_map["CanControllerSeg2"] + 3
    assert 40_000_000 / ((changed_map["CanControllerFdBaudRatePRESDIV"] + 1) * tq) == 2_000_000


def test_clock_lookup_unresolved_fallback_and_unset_baudrate_guard(qtbot, tmp_path, monkeypatch):
    project, can_mgr, _ctrl, nom, nom_def, fd, fd_def = _build_can_mcu_project(tmp_path, resolve_refs=False)

    panel = DaVinciConfigPanel()
    qtbot.addWidget(panel)

    # Unresolved reference still resolves via project.get_instance_by_path
    panel.show_instance(fd, fd_def, can_mgr, project)
    assert panel._get_can_clock_frequency() == 40_000_000

    # When CanControllerBaudRate has min_value=10.0 and is unset ("(未配置)" -> sentinel value 9.0),
    # clicking calc button warns instead of running with 9 kbps
    panel.show_instance(nom, nom_def, can_mgr, project)
    warnings = []
    monkeypatch.setattr(QMessageBox, "warning", lambda _p, title, msg: warnings.append((title, msg)))

    nom_editor = _find_table_editor(panel, "CanControllerBaudRate")
    assert nom_editor is not None
    spin = nom_editor.findChild(QDoubleSpinBox)
    calc_btn = nom_editor.findChild(QToolButton)
    assert spin is not None and calc_btn is not None
    assert spin.specialValueText() == "(未配置)"
    assert spin.value() == spin.minimum()  # 9.0 > 0 sentinel!

    calc_btn.click()
    assert len(warnings) == 1
    assert "无效值" in warnings[0][0]
