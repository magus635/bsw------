"""Tests for ECUC-FOREIGN-REFERENCE-DEF and ECUC-INSTANCE-REFERENCE-DEF support."""

from pathlib import Path
from types import SimpleNamespace
from lxml import etree

from autosar_configurator.core.ai.dependency_analyzer import DependencyAnalyzer
from autosar_configurator.core.config_manager import ConfigurationManager
from autosar_configurator.core.hardware.generic_mapper import (
    GenericResourceMapper,
    MappingAction,
    MappingActionType,
)
from autosar_configurator.core.model import definition_refs as defrefs
from autosar_configurator.core.model.configuration_model import (
    EcucContainerValue,
    EcucModuleConfiguration,
    EcucParameterValue,
    EcucReferenceValue,
)
from autosar_configurator.core.model.definition_model import (
    EcucContainerDef,
    EcucModuleDef,
    EcucReferenceDef,
)
from autosar_configurator.core.parser.arxml_parser import ArxmlParser
from autosar_configurator.core.parser.ecuc_def_parser import EcucDefParser
from autosar_configurator.core.rules.reference_rules import RequiredReferenceRule
from autosar_configurator.core.serializer.ecuc_serializer import EcucValueSerializer
from autosar_configurator.generator.rte.bootstrap import builtin_rte_bswmd_path
from autosar_configurator.ui.commands import SetReferenceCommand


FOREIGN_DEF_ARXML = """<?xml version="1.0" encoding="UTF-8"?>
<AUTOSAR xmlns="http://autosar.org/schema/r4.0">
  <AR-PACKAGES>
    <AR-PACKAGE>
      <SHORT-NAME>MICROSAR</SHORT-NAME>
      <ELEMENTS>
        <ECUC-MODULE-DEF>
          <SHORT-NAME>Rte</SHORT-NAME>
          <CONTAINERS>
            <ECUC-PARAM-CONF-CONTAINER-DEF>
              <SHORT-NAME>RteBswModuleInstance</SHORT-NAME>
              <LOWER-MULTIPLICITY>0</LOWER-MULTIPLICITY>
              <UPPER-MULTIPLICITY-INFINITE>true</UPPER-MULTIPLICITY-INFINITE>
              <REFERENCES>
                <ECUC-FOREIGN-REFERENCE-DEF>
                  <SHORT-NAME>RteBswImplementationRef</SHORT-NAME>
                  <DESC><L-2 L="EN">Reference to BswImplementation</L-2></DESC>
                  <LOWER-MULTIPLICITY>1</LOWER-MULTIPLICITY>
                  <UPPER-MULTIPLICITY>1</UPPER-MULTIPLICITY>
                  <ORIGIN>AUTOSAR_ECUC</ORIGIN>
                  <DESTINATION-TYPE>BSW-IMPLEMENTATION</DESTINATION-TYPE>
                </ECUC-FOREIGN-REFERENCE-DEF>
                <ECUC-FOREIGN-REFERENCE-DEF>
                  <SHORT-NAME>RteBswExclusiveAreaRef</SHORT-NAME>
                  <LOWER-MULTIPLICITY>0</LOWER-MULTIPLICITY>
                  <UPPER-MULTIPLICITY-INFINITE>true</UPPER-MULTIPLICITY-INFINITE>
                  <DESTINATION-TYPE>EXCLUSIVE-AREA</DESTINATION-TYPE>
                </ECUC-FOREIGN-REFERENCE-DEF>
                <ECUC-INSTANCE-REFERENCE-DEF>
                  <SHORT-NAME>RteSoftwareComponentReadRef</SHORT-NAME>
                  <LOWER-MULTIPLICITY>0</LOWER-MULTIPLICITY>
                  <UPPER-MULTIPLICITY>2</UPPER-MULTIPLICITY>
                  <ORIGIN>Vector Informatik</ORIGIN>
                  <DESTINATION-CONTEXT>ROOT-SW-COMPOSITION-PROTOTYPE SW-COMPONENT-PROTOTYPE</DESTINATION-CONTEXT>
                  <DESTINATION-TYPE>VARIABLE-ACCESS</DESTINATION-TYPE>
                </ECUC-INSTANCE-REFERENCE-DEF>
                <ECUC-REFERENCE-DEF>
                  <SHORT-NAME>RteOsAppRef</SHORT-NAME>
                  <LOWER-MULTIPLICITY>0</LOWER-MULTIPLICITY>
                  <UPPER-MULTIPLICITY>1</UPPER-MULTIPLICITY>
                  <DESTINATION-REF DEST="ECUC-PARAM-CONF-CONTAINER-DEF">/MICROSAR/Os/OsApplication</DESTINATION-REF>
                </ECUC-REFERENCE-DEF>
              </REFERENCES>
            </ECUC-PARAM-CONF-CONTAINER-DEF>
          </CONTAINERS>
        </ECUC-MODULE-DEF>
      </ELEMENTS>
    </AR-PACKAGE>
  </AR-PACKAGES>
</AUTOSAR>
"""


def _parse_def_from_xml(tmp_path: Path, xml_text: str) -> EcucModuleDef:
    p = tmp_path / "Rte_def.arxml"
    p.write_text(xml_text, encoding="utf-8")
    return EcucDefParser().parse_module_def_file(p)


def test_parse_foreign_and_instance_reference_definitions(tmp_path: Path):
    module_def = _parse_def_from_xml(tmp_path, FOREIGN_DEF_ARXML)
    inst_def = module_def.containers["RteBswModuleInstance"]

    impl_ref = inst_def.references["RteBswImplementationRef"]
    assert impl_ref.reference_kind == "FOREIGN"
    assert impl_ref.is_foreign_reference is True
    assert impl_ref.is_instance_reference is False
    assert impl_ref.targets_container is False
    assert impl_ref.destination_ref == ""
    assert impl_ref.destination_meta_class == "BSW-IMPLEMENTATION"
    assert impl_ref.destination_context == []
    assert impl_ref.lower_multiplicity == 1
    assert impl_ref.upper_multiplicity == 1
    assert defrefs.reference_dest(impl_ref) == defrefs.FOREIGN_REFERENCE_DEST

    ea_ref = inst_def.references["RteBswExclusiveAreaRef"]
    assert ea_ref.upper_multiplicity == -1
    assert ea_ref.destination_meta_class == "EXCLUSIVE-AREA"

    read_iref = inst_def.references["RteSoftwareComponentReadRef"]
    assert read_iref.reference_kind == "INSTANCE"
    assert read_iref.is_instance_reference is True
    assert read_iref.is_foreign_reference is False
    assert read_iref.targets_container is False
    assert read_iref.destination_ref == ""
    assert read_iref.destination_meta_class == "VARIABLE-ACCESS"
    assert read_iref.destination_context == [
        "ROOT-SW-COMPOSITION-PROTOTYPE",
        "SW-COMPONENT-PROTOTYPE",
    ]
    assert read_iref.origin == "Vector Informatik"
    assert read_iref.upper_multiplicity == 2
    assert defrefs.reference_dest(read_iref) == defrefs.INSTANCE_REFERENCE_DEST

    os_ref = inst_def.references["RteOsAppRef"]
    assert os_ref.reference_kind == "CONTAINER"
    assert os_ref.targets_container is True
    assert os_ref.destination_ref == "/MICROSAR/Os/OsApplication"
    assert defrefs.reference_dest(os_ref) == defrefs.REFERENCE_DEST


def test_parse_builtin_and_vendor_rte_bswmd_foreign_refs():
    builtin_def = EcucDefParser().parse_module_def_file(builtin_rte_bswmd_path())
    bsw_inst = builtin_def.containers["RteBswModuleInstance"]
    assert "RteBswModuleConfigurationRef" in bsw_inst.references
    assert "RteBswImplementationRef" in bsw_inst.references
    assert bsw_inst.references["RteBswImplementationRef"].targets_container is False
    assert bsw_inst.references["RteBswImplementationRef"].destination_meta_class == "BSW-IMPLEMENTATION"

    ea_impl = bsw_inst.sub_containers["RteBswExclusiveAreaImpl"]
    assert "RteBswExclusiveAreaRef" in ea_impl.references
    assert ea_impl.references["RteBswExclusiveAreaRef"].destination_meta_class == "EXCLUSIVE-AREA"

    swc_inst = builtin_def.containers["RteSwComponentInstance"]
    assert "RteSoftwareComponentInstanceRef" in swc_inst.references
    assert swc_inst.references["RteSoftwareComponentInstanceRef"].targets_container is False

    vendor_path = Path("/Users/qlwang/Desktop/未命名文件夹/mcuapp/Components/Rte/BSWMD/Rte_bswmd.arxml")
    if vendor_path.is_file():
        vendor_def = EcucDefParser().parse_module_def_file(vendor_path)
        v_opt = vendor_def.containers["RteExclusiveAccessOptimization"]
        v_read = v_opt.references["RteSoftwareComponentReadRef"]
        assert v_read.is_instance_reference is True
        assert v_read.destination_meta_class == "VARIABLE-ACCESS"
        assert v_read.destination_context == [
            "ROOT-SW-COMPOSITION-PROTOTYPE",
            "SW-COMPONENT-PROTOTYPE",
        ]
        v_trig = vendor_def.containers["RteSwComponentInstance"].sub_containers["RteExternalTriggerConfig"].references["RteSwcTriggerSourceRef"]
        assert v_trig.is_instance_reference is True
        assert v_trig.destination_context == ["P-PORT-PROTOTYPE"]


def test_container_target_consumers_skip_foreign_definitions(tmp_path: Path):
    module_def = _parse_def_from_xml(tmp_path, FOREIGN_DEF_ARXML)
    cfg = EcucModuleConfiguration(short_name="Rte", definition_ref="/MICROSAR/Rte")
    inst = EcucContainerValue(
        short_name="Com",
        definition_ref="/MICROSAR/Rte/RteBswModuleInstance",
    )
    inst.reference_values["RteBswImplementationRef"] = EcucReferenceValue(
        definition_ref="/MICROSAR/Rte/RteBswModuleInstance/RteBswImplementationRef",
        value_ref="Com_Impl",
        dest_type=None,
    )
    inst.reference_values["RteSoftwareComponentReadRef"] = EcucReferenceValue(
        definition_ref="/MICROSAR/Rte/RteBswModuleInstance/RteSoftwareComponentReadRef",
        value_ref="/Swc/Port/Var",
        dest_type=None,
    )
    cfg.add_container(inst)

    mgr = ConfigurationManager(module_def)
    mgr.configuration = cfg

    # _qualify_bare_references skips foreign refs without modifying bare value_ref
    assert mgr._qualify_bare_references() == 0
    assert inst.reference_values["RteBswImplementationRef"].value_ref == "Com_Impl"

    # repair_definition_refs sets specific foreign/instance DEST and skips container lookup
    mgr.repair_definition_refs()
    assert inst.reference_values["RteBswImplementationRef"].dest_type == defrefs.FOREIGN_REFERENCE_DEST
    assert inst.reference_values["RteSoftwareComponentReadRef"].dest_type == defrefs.INSTANCE_REFERENCE_DEST
    assert inst.reference_values["RteSoftwareComponentReadRef"].is_instance_reference is True

    # SetReferenceCommand redo/undo does NOT resolve as container or mark PATH_NOT_FOUND
    cmd = SetReferenceCommand(mgr, inst, "RteBswImplementationRef", "/MICROSAR/Com_Impl")
    cmd.redo()
    rv = inst.reference_values["RteBswImplementationRef"]
    assert rv.value_ref == "/MICROSAR/Com_Impl"
    assert rv.dest_type == defrefs.FOREIGN_REFERENCE_DEST
    assert rv.target is None
    assert rv.resolution_error is None
    cmd.undo()
    assert inst.reference_values["RteBswImplementationRef"].value_ref == "Com_Impl"
    assert inst.reference_values["RteBswImplementationRef"].resolution_error is None

    # GenericResourceMapper applies foreign ref with proper dest_type
    action = MappingAction(
        action_type=MappingActionType.SET_REFERENCE,
        module="Rte",
        container_path="Com",
        parameter_name="RteBswImplementationRef",
        value="/MICROSAR/Com_Impl_Mapped",
    )
    map_res = GenericResourceMapper.apply_actions([action], mgr)
    assert map_res.applied == 1
    assert inst.reference_values["RteBswImplementationRef"].dest_type == defrefs.FOREIGN_REFERENCE_DEST

    # DependencyAnalyzer ignores foreign refs with empty destination_ref cleanly
    analyzer = DependencyAnalyzer()
    analyzer.cross_module_refs = []
    fake_proj = SimpleNamespace(module_managers={"Rte": mgr})
    analyzer.extract_project_parameters(fake_proj)
    assert [r["reference_name"] for r in analyzer.cross_module_refs] == ["RteOsAppRef"]

    # vendor_reference ignores foreign refs when selecting the unique container-ref fallback
    cdef = EcucContainerDef(short_name="RegionSelect", definition_ref="/V/M/RegionSelect")
    cdef.add_reference(EcucReferenceDef(
        short_name="MemoryBlockRef",
        destination_ref="/V/M/MemoryBlock",
        reference_kind="CONTAINER",
    ))
    cdef.add_reference(EcucReferenceDef(
        short_name="ForeignTagRef",
        destination_ref="",
        reference_kind="FOREIGN",
        destination_meta_class="SOME-TAG",
    ))
    assert cdef.vendor_reference("RegionSelect") == "MemoryBlockRef"


def test_required_reference_rule_checks_foreign_single_and_multi_multiplicity(tmp_path: Path):
    module_def = _parse_def_from_xml(tmp_path, FOREIGN_DEF_ARXML)
    cfg = EcucModuleConfiguration(short_name="Rte", definition_ref="/MICROSAR/Rte")
    inst = EcucContainerValue(
        short_name="Com",
        definition_ref="/MICROSAR/Rte/RteBswModuleInstance",
    )
    cfg.add_container(inst)

    rule = RequiredReferenceRule()
    # Unset required foreign ref -> error mentioning meta class
    res_missing = rule.validate(module_def, cfg)
    assert res_missing.error_count == 1
    assert "RteBswImplementationRef" in res_missing.errors[0].message
    assert "BSW-IMPLEMENTATION" in (res_missing.errors[0].details or "")

    # Satisfied via single reference + within upper_multiplicity=2 for multi-ref -> valid
    inst.set_reference_value(
        "RteBswImplementationRef",
        "/MICROSAR/Com_Impl",
        "/MICROSAR/Rte/RteBswModuleInstance/RteBswImplementationRef",
        dest_type=defrefs.FOREIGN_REFERENCE_DEST,
    )
    for i in range(2):
        inst.add_multi_reference_value(
            "RteSoftwareComponentReadRef",
            f"/Comp/Port/Var_{i}",
            "/MICROSAR/Rte/RteBswModuleInstance/RteSoftwareComponentReadRef",
            i,
            dest_type=defrefs.INSTANCE_REFERENCE_DEST,
            is_instance_reference=True,
        )
    res_ok = rule.validate(module_def, cfg)
    assert res_ok.error_count == 0

    # Exceeding upper_multiplicity=2 -> error
    inst.add_multi_reference_value(
        "RteSoftwareComponentReadRef",
        "/Comp/Port/Var_2",
        "/MICROSAR/Rte/RteBswModuleInstance/RteSoftwareComponentReadRef",
        2,
        dest_type=defrefs.INSTANCE_REFERENCE_DEST,
        is_instance_reference=True,
    )
    res_over = rule.validate(module_def, cfg)
    assert res_over.error_count == 1
    assert "allows at most 2" in res_over.errors[0].message

    # Required multi-valued reference satisfied by multi_reference_values (no false positive)
    inst_def = module_def.containers["RteBswModuleInstance"]
    inst_def.references["RteBswExclusiveAreaRef"].lower_multiplicity = 2
    inst_def.references["RteSoftwareComponentReadRef"].upper_multiplicity = 5
    inst.add_multi_reference_value(
        "RteBswExclusiveAreaRef",
        "/IB/Com/EA_0",
        "/MICROSAR/Rte/RteBswModuleInstance/RteBswExclusiveAreaRef",
        0,
        dest_type=defrefs.FOREIGN_REFERENCE_DEST,
    )
    res_partial = rule.validate(module_def, cfg)
    assert res_partial.error_count == 1
    assert "requires at least 2" in res_partial.errors[0].message

    inst.add_multi_reference_value(
        "RteBswExclusiveAreaRef",
        "/IB/Com/EA_1",
        "/MICROSAR/Rte/RteBswModuleInstance/RteBswExclusiveAreaRef",
        1,
        dest_type=defrefs.FOREIGN_REFERENCE_DEST,
    )
    res_satisfied = rule.validate(module_def, cfg)
    assert res_satisfied.error_count == 0


def test_foreign_and_instance_ref_values_roundtrip_with_module_def(tmp_path: Path):
    module_def = _parse_def_from_xml(tmp_path, FOREIGN_DEF_ARXML)
    val_xml = """<?xml version="1.0" encoding="UTF-8"?>
<AUTOSAR xmlns="http://autosar.org/schema/r4.0">
  <AR-PACKAGES><AR-PACKAGE><SHORT-NAME>ActiveEcuC</SHORT-NAME><ELEMENTS>
    <ECUC-MODULE-CONFIGURATION-VALUES>
      <SHORT-NAME>Rte</SHORT-NAME>
      <DEFINITION-REF DEST="ECUC-MODULE-DEF">/MICROSAR/Rte</DEFINITION-REF>
      <CONTAINERS>
        <ECUC-CONTAINER-VALUE>
          <SHORT-NAME>Com</SHORT-NAME>
          <DEFINITION-REF DEST="ECUC-PARAM-CONF-CONTAINER-DEF">/MICROSAR/Rte/RteBswModuleInstance</DEFINITION-REF>
          <REFERENCE-VALUES>
            <ECUC-REFERENCE-VALUE>
              <DEFINITION-REF DEST="ECUC-FOREIGN-REFERENCE-DEF">/MICROSAR/Rte/RteBswModuleInstance/RteBswImplementationRef</DEFINITION-REF>
              <VALUE-REF DEST="BSW-IMPLEMENTATION">/MICROSAR/Com_Impl</VALUE-REF>
            </ECUC-REFERENCE-VALUE>
            <ECUC-INSTANCE-REFERENCE-VALUE>
              <DEFINITION-REF DEST="ECUC-INSTANCE-REFERENCE-DEF">/MICROSAR/Rte/RteBswModuleInstance/RteSoftwareComponentReadRef</DEFINITION-REF>
              <VALUE-IREF>
                <CONTEXT-ELEMENT-REF DEST="ROOT-SW-COMPOSITION-PROTOTYPE">/Sys/Root</CONTEXT-ELEMENT-REF>
                <CONTEXT-ELEMENT-REF DEST="SW-COMPONENT-PROTOTYPE">/Sys/Root/MotorCtrl</CONTEXT-ELEMENT-REF>
                <TARGET-REF DEST="VARIABLE-ACCESS">/Swc/MotorCtrl/IB/Run/Read_Speed</TARGET-REF>
              </VALUE-IREF>
            </ECUC-INSTANCE-REFERENCE-VALUE>
          </REFERENCE-VALUES>
        </ECUC-CONTAINER-VALUE>
      </CONTAINERS>
    </ECUC-MODULE-CONFIGURATION-VALUES>
  </ELEMENTS></AR-PACKAGE></AR-PACKAGES>
</AUTOSAR>"""
    root = etree.fromstring(val_xml.encode("utf-8"))
    cfg = ArxmlParser().parse_all_module_configurations(root)[0]
    mgr = ConfigurationManager(module_def)
    mgr.configuration = cfg
    mgr.repair_definition_refs()

    out_file = tmp_path / "Rte_out.arxml"
    EcucValueSerializer().serialize_to_file(cfg, out_file)

    reloaded = ArxmlParser().parse_all_module_configurations(etree.parse(str(out_file)).getroot())[0]
    c = reloaded.containers[0]
    f_ref = c.reference_values["RteBswImplementationRef"]
    assert f_ref.dest_type == defrefs.FOREIGN_REFERENCE_DEST
    assert f_ref.value_ref_dest == "BSW-IMPLEMENTATION"
    assert f_ref.value_ref == "/MICROSAR/Com_Impl"

    i_ref = c.reference_values["RteSoftwareComponentReadRef"]
    assert i_ref.dest_type == defrefs.INSTANCE_REFERENCE_DEST
    assert i_ref.is_instance_reference is True
    assert i_ref.value_ref_dest == "VARIABLE-ACCESS"
    assert i_ref.value_ref == "/Swc/MotorCtrl/IB/Run/Read_Speed"
    assert i_ref.context_element_refs == [
        ("ROOT-SW-COMPOSITION-PROTOTYPE", "/Sys/Root"),
        ("SW-COMPONENT-PROTOTYPE", "/Sys/Root/MotorCtrl"),
    ]
