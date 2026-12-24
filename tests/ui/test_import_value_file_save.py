"""Tests for Import Value File dirty tracking and Save Project persistence."""
import json
from types import SimpleNamespace

from PySide6.QtGui import QKeySequence
from PySide6.QtWidgets import QFileDialog, QMessageBox

from autosar_configurator.core.config_manager import ConfigurationManager
from autosar_configurator.core.model.definition_model import (
    EcucContainerDef,
    EcucModuleDef,
    EcucParameterDef,
    EcucParameterType,
    EcucReferenceDef,
)
from autosar_configurator.core.workspace_manager import ModuleEntry, WorkspaceManager
from autosar_configurator.ui.controllers.project_controller import ProjectController
from autosar_configurator.ui.davinci_main_window import DaVinciMainWindow

OLD_REF = "/ActiveEcuC/Can/CanConfigSet/CT_MotorDomain_f3e5a0ca"
NEW_REF = "/Can/Can/CanConfigSet/CT_CAN3_32e49dc6"


def _resource_module_def() -> EcucModuleDef:
    alloc = EcucContainerDef(
        short_name="ResourceAllocation",
        definition_ref="/THA6_AS440_FuSa/Resource/ResourceCoreConfigSet/ResourceCoreConfig/ResourceAllocation",
        upper_multiplicity=-1,
        parameters={
            "ResourceModule": EcucParameterDef(
                short_name="ResourceModule",
                param_type=EcucParameterType.ENUMERATION,
                definition_ref="/THA6_AS440_FuSa/Resource/ResourceCoreConfigSet/ResourceCoreConfig/ResourceAllocation/ResourceModule",
                literals=["CAN", "PWM", "SPI"],
            )
        },
        references={
            "ResourceModuleRef": EcucReferenceDef(
                short_name="ResourceModuleRef",
                definition_ref="/THA6_AS440_FuSa/Resource/ResourceCoreConfigSet/ResourceCoreConfig/ResourceAllocation/ResourceModuleRef",
                destination_ref="/THA6_AS440_FuSa/Can/CanConfigSet/CanController",
            )
        },
    )
    core = EcucContainerDef(
        short_name="ResourceCoreConfig",
        definition_ref="/THA6_AS440_FuSa/Resource/ResourceCoreConfigSet/ResourceCoreConfig",
        upper_multiplicity=2,
        sub_containers={"ResourceAllocation": alloc},
    )
    cset = EcucContainerDef(
        short_name="ResourceCoreConfigSet",
        definition_ref="/THA6_AS440_FuSa/Resource/ResourceCoreConfigSet",
        sub_containers={"ResourceCoreConfig": core},
    )
    return EcucModuleDef(
        short_name="Resource",
        definition_ref="/THA6_AS440_FuSa/Resource",
        ar_path="/THA6_AS440_FuSa/Resource",
        containers={"ResourceCoreConfigSet": cset},
    )


def _resource_xml(can_ref: str) -> str:
    return f"""<?xml version='1.0' encoding='UTF-8'?>
<AUTOSAR xmlns="http://autosar.org/schema/r4.0">
  <AR-PACKAGES>
    <AR-PACKAGE>
      <SHORT-NAME>Resource</SHORT-NAME>
      <ELEMENTS>
        <ECUC-MODULE-CONFIGURATION-VALUES>
          <SHORT-NAME>Resource</SHORT-NAME>
          <DEFINITION-REF DEST="ECUC-MODULE-DEF">/THA6_AS440_FuSa/Resource</DEFINITION-REF>
          <IMPLEMENTATION-CONFIG-VARIANT>VARIANT-PRE-COMPILE</IMPLEMENTATION-CONFIG-VARIANT>
          <CONTAINERS>
            <ECUC-CONTAINER-VALUE>
              <SHORT-NAME>ResourceCoreConfigSet</SHORT-NAME>
              <DEFINITION-REF DEST="ECUC-PARAM-CONF-CONTAINER-DEF">/THA6_AS440_FuSa/Resource/ResourceCoreConfigSet</DEFINITION-REF>
              <SUB-CONTAINERS>
                <ECUC-CONTAINER-VALUE>
                  <SHORT-NAME>ResourceCoreConfig_0</SHORT-NAME>
                  <DEFINITION-REF DEST="ECUC-PARAM-CONF-CONTAINER-DEF">/THA6_AS440_FuSa/Resource/ResourceCoreConfigSet/ResourceCoreConfig</DEFINITION-REF>
                  <SUB-CONTAINERS>
                    <ECUC-CONTAINER-VALUE>
                      <SHORT-NAME>ResourceAllocation</SHORT-NAME>
                      <DEFINITION-REF DEST="ECUC-PARAM-CONF-CONTAINER-DEF">/THA6_AS440_FuSa/Resource/ResourceCoreConfigSet/ResourceCoreConfig/ResourceAllocation</DEFINITION-REF>
                      <PARAMETER-VALUES>
                        <ECUC-TEXTUAL-PARAM-VALUE>
                          <DEFINITION-REF DEST="ECUC-ENUMERATION-PARAM-DEF">/THA6_AS440_FuSa/Resource/ResourceCoreConfigSet/ResourceCoreConfig/ResourceAllocation/ResourceModule</DEFINITION-REF>
                          <VALUE>CAN</VALUE>
                        </ECUC-TEXTUAL-PARAM-VALUE>
                      </PARAMETER-VALUES>
                      <REFERENCE-VALUES>
                        <ECUC-REFERENCE-VALUE>
                          <DEFINITION-REF DEST="ECUC-CHOICE-REFERENCE-DEF">/THA6_AS440_FuSa/Resource/ResourceCoreConfigSet/ResourceCoreConfig/ResourceAllocation/ResourceModuleRef</DEFINITION-REF>
                          <VALUE-REF DEST="ECUC-CONTAINER-VALUE">{can_ref}</VALUE-REF>
                        </ECUC-REFERENCE-VALUE>
                      </REFERENCE-VALUES>
                    </ECUC-CONTAINER-VALUE>
                  </SUB-CONTAINERS>
                </ECUC-CONTAINER-VALUE>
              </SUB-CONTAINERS>
            </ECUC-CONTAINER-VALUE>
          </CONTAINERS>
        </ECUC-MODULE-CONFIGURATION-VALUES>
      </ELEMENTS>
    </AR-PACKAGE>
  </AR-PACKAGES>
</AUTOSAR>
"""


def _make_fake_window(tmp_path):
    proj_dir = tmp_path / "proj"
    cfg_dir = proj_dir / "config"
    cfg_dir.mkdir(parents=True)
    res_arxml = cfg_dir / "Resource.arxml"
    res_arxml.write_text(_resource_xml(OLD_REF), encoding="utf-8")

    wm = WorkspaceManager()
    dpa_path = proj_dir / "TestProj.dpa"
    project = wm.create_project("TestProj", dpa_path, format_version=8)
    mdef = _resource_module_def()
    res_mgr = ConfigurationManager(mdef)
    res_mgr.load_configuration(res_arxml)

    project.module_managers["Resource"] = res_mgr
    project.module_defs["Resource"] = proj_dir / "Resource_Def.arxml"
    project.module_entries["Resource"] = ModuleEntry(
        name="Resource",
        definition="/THA6_AS440_FuSa/Resource",
        library=0,
        config_path="config/Resource.arxml",
        pre_unlocked=[],
        package_record={},
        base_hash=None,
    )

    messages = []
    enabled_states = []
    undo_cleared = []

    class _StatusBar:
        def showMessage(self, msg, _timeout=0):
            messages.append(msg)

    class _Action:
        def __init__(self):
            self._enabled = False

        def setEnabled(self, v):
            self._enabled = bool(v)
            enabled_states.append(bool(v))

        def isEnabled(self):
            return self._enabled

    class _Stub:
        def __getattr__(self, _name):
            return lambda *a, **kw: None

    win = SimpleNamespace(
        current_project=project,
        current_project_file=dpa_path,
        workspace_manager=wm,
        config_manager=res_mgr,
        _has_unsaved_changes=False,
        save_project_action=_Action(),
        undo_stack=SimpleNamespace(clear=lambda: undo_cleared.append(True)),
        tree_view=_Stub(),
        config_panel=_Stub(),
        statusbar=_StatusBar(),
        _update_window_title=lambda: None,
        refresh_home_dashboard=lambda: None,
        refresh_unresolved_references=lambda: 0,
    )
    return win, project, res_mgr, res_arxml, dpa_path, messages, undo_cleared


def test_import_value_file_marks_modified_and_saves(tmp_path, monkeypatch):
    win, project, res_mgr, res_arxml, dpa_path, messages, undo_cleared = _make_fake_window(tmp_path)
    epc_file = tmp_path / "Resource.epc"
    epc_file.write_text(_resource_xml(NEW_REF), encoding="utf-8")

    monkeypatch.setattr(QFileDialog, "getOpenFileName", lambda *a, **kw: (str(epc_file), "EPC"))
    monkeypatch.setattr(QMessageBox, "question", lambda *a, **kw: QMessageBox.Yes)
    monkeypatch.setattr(QMessageBox, "information", lambda *a, **kw: None)

    controller = ProjectController(win)
    controller.import_value_file()

    assert res_mgr.configuration.is_modified is True
    assert win._has_unsaved_changes is True
    assert win.save_project_action.isEnabled() is True
    assert undo_cleared == [True]
    assert project.module_provenance["Resource"]["origin"] == "eb-import"
    assert project.module_provenance["Resource"]["source_epc"] == epc_file.as_posix()

    controller.save_project()

    saved_xml = res_arxml.read_text(encoding="utf-8")
    assert NEW_REF in saved_xml
    assert OLD_REF not in saved_xml

    dpa_data = json.loads(dpa_path.read_text(encoding="utf-8"))
    res_entry = next(m for m in dpa_data["modules"] if m["name"] == "Resource")
    assert res_entry["origin"] == "eb-import"
    assert res_entry["source_epc"] == epc_file.as_posix()

    assert any("1 module(s) updated" in m for m in messages)
    assert not any("no changes" in m for m in messages)
    assert res_mgr.configuration.is_modified is False
    assert win._has_unsaved_changes is False


def test_save_project_resyncs_workspace_manager_current_project(tmp_path):
    win, project, res_mgr, res_arxml, _dpa_path, messages, _ = _make_fake_window(tmp_path)
    epc_file = tmp_path / "Resource.epc"
    epc_file.write_text(_resource_xml(NEW_REF), encoding="utf-8")
    res_mgr.load_configuration(epc_file)
    res_mgr.configuration.is_modified = True
    win._has_unsaved_changes = True
    # Simulate desynced workspace_manager.current_project
    win.workspace_manager.current_project = None

    controller = ProjectController(win)
    controller.save_project()

    assert win.workspace_manager.current_project is project
    assert NEW_REF in res_arxml.read_text(encoding="utf-8")
    assert any("1 module(s) updated" in m for m in messages)
    assert win._has_unsaved_changes is False


def test_save_project_action_shortcuts_include_ctrl_s_and_ctrl_shift_s(qtbot):
    win = DaVinciMainWindow()
    qtbot.addWidget(win)
    shortcuts = {s.toString() for s in win.save_project_action.shortcuts()}
    assert QKeySequence("Ctrl+Shift+S").toString() in shortcuts
    assert QKeySequence(QKeySequence.Save).toString() in shortcuts
