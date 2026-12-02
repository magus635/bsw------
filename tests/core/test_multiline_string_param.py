"""ECUC-MULTILINE-STRING parameter definition, parsing, ConfigurationManager, and save round-trip."""
from pathlib import Path

import pytest
from lxml import etree

from autosar_configurator.core.config_manager import ConfigurationManager
from autosar_configurator.core.model.definition_model import EcucParameterType
from autosar_configurator.core.parser.arxml_parser import ArxmlParser
from autosar_configurator.core.parser.ecuc_def_parser import EcucDefParser
from autosar_configurator.core.parser.xdm_config_parser import XdmConfigParser
from autosar_configurator.core.serializer.ecuc_serializer import EcucValueSerializer

BSWMD_XML = """<?xml version="1.0" encoding="UTF-8"?>
<AUTOSAR xmlns="http://autosar.org/schema/r4.0">
  <AR-PACKAGES>
    <AR-PACKAGE>
      <SHORT-NAME>MICROSAR</SHORT-NAME>
      <ELEMENTS>
        <ECUC-MODULE-DEF>
          <SHORT-NAME>vBRS</SHORT-NAME>
          <CONTAINERS>
            <ECUC-PARAM-CONF-CONTAINER-DEF>
              <SHORT-NAME>vBRSGeneral</SHORT-NAME>
              <LOWER-MULTIPLICITY>1</LOWER-MULTIPLICITY>
              <UPPER-MULTIPLICITY>1</UPPER-MULTIPLICITY>
              <PARAMETERS>
                <ECUC-MULTILINE-STRING-PARAM-DEF>
                  <SHORT-NAME>vBRSMakefileUserCode</SHORT-NAME>
                  <LOWER-MULTIPLICITY>0</LOWER-MULTIPLICITY>
                  <UPPER-MULTIPLICITY>1</UPPER-MULTIPLICITY>
                  <ECUC-MULTILINE-STRING-PARAM-DEF-VARIANTS>
                    <ECUC-MULTILINE-STRING-PARAM-DEF-CONDITIONAL>
                      <DEFAULT-VALUE>LINE_A = 1
LINE_B = 2</DEFAULT-VALUE>
                    </ECUC-MULTILINE-STRING-PARAM-DEF-CONDITIONAL>
                  </ECUC-MULTILINE-STRING-PARAM-DEF-VARIANTS>
                </ECUC-MULTILINE-STRING-PARAM-DEF>
              </PARAMETERS>
            </ECUC-PARAM-CONF-CONTAINER-DEF>
          </CONTAINERS>
        </ECUC-MODULE-DEF>
      </ELEMENTS>
    </AR-PACKAGE>
  </AR-PACKAGES>
</AUTOSAR>
"""


def _ecuc_xml(value_text: str) -> str:
    from xml.sax.saxutils import escape

    escaped = escape(value_text)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<AUTOSAR xmlns="http://autosar.org/schema/r4.0">
  <AR-PACKAGES>
    <AR-PACKAGE>
      <SHORT-NAME>ActiveEcuC</SHORT-NAME>
      <ELEMENTS>
        <ECUC-MODULE-CONFIGURATION-VALUES>
          <SHORT-NAME>vBRS</SHORT-NAME>
          <DEFINITION-REF DEST="ECUC-MODULE-DEF">/MICROSAR/vBRS</DEFINITION-REF>
          <CONTAINERS>
            <ECUC-CONTAINER-VALUE>
              <SHORT-NAME>vBRSGeneral</SHORT-NAME>
              <DEFINITION-REF DEST="ECUC-PARAM-CONF-CONTAINER-DEF">/MICROSAR/vBRS/vBRSGeneral</DEFINITION-REF>
              <PARAMETER-VALUES>
                <ECUC-TEXTUAL-PARAM-VALUE>
                  <DEFINITION-REF DEST="ECUC-MULTILINE-STRING-PARAM-DEF">/MICROSAR/vBRS/vBRSGeneral/vBRSMakefileUserCode</DEFINITION-REF>
                  <VALUE>{escaped}</VALUE>
                </ECUC-TEXTUAL-PARAM-VALUE>
              </PARAMETER-VALUES>
            </ECUC-CONTAINER-VALUE>
          </CONTAINERS>
        </ECUC-MODULE-CONFIGURATION-VALUES>
      </ELEMENTS>
    </AR-PACKAGE>
  </AR-PACKAGES>
</AUTOSAR>
"""


def test_bswmd_parses_multiline_string_param_def(tmp_path: Path):
    def_file = tmp_path / "vBRS_bswmd.arxml"
    def_file.write_text(BSWMD_XML, encoding="utf-8")

    module_def = EcucDefParser().parse_module_def_file(def_file)
    param_def = module_def.containers["vBRSGeneral"].parameters["vBRSMakefileUserCode"]
    assert param_def.param_type == EcucParameterType.MULTILINE_STRING
    assert param_def.default_value == "LINE_A = 1\nLINE_B = 2"


@pytest.mark.parametrize(
    "text",
    [
        "CFLAGS += -DBRS_USER_FLAG\nLDFLAGS += --datacompressor=off",
        "  indented line\n\nline with <angle> & ampersand\n",
        "TRUE\nNone",
        "",
    ],
)
def test_vbrs_makefile_user_code_arxml_roundtrip(tmp_path: Path, text: str):
    src = tmp_path / "vBRS_ecuc.arxml"
    src.write_text(_ecuc_xml(text), encoding="utf-8")

    parser = ArxmlParser()
    (loaded,) = parser.parse_all_module_configurations(etree.parse(str(src)).getroot())
    param = loaded.containers[0].parameter_values["vBRSMakefileUserCode"]
    assert param.dest_type == "ECUC-MULTILINE-STRING-PARAM-DEF"
    assert param.value == text

    # Round-trip via serialize_to_file and export_epc
    serializer = EcucValueSerializer(use_namespaces=True, pretty_print=True)
    for out_name, use_epc in (("saved.arxml", False), ("exported.epc", True)):
        out = tmp_path / out_name
        if use_epc:
            serializer.export_epc(loaded, out)
        else:
            serializer.serialize_to_file(loaded, out)

        (reloaded,) = parser.parse_all_module_configurations(etree.parse(str(out)).getroot())
        reloaded_param = reloaded.containers[0].parameter_values["vBRSMakefileUserCode"]
        assert reloaded_param.dest_type == "ECUC-MULTILINE-STRING-PARAM-DEF"
        assert reloaded_param.value == text


def test_config_manager_sets_and_persists_multiline_string(tmp_path: Path):
    def_file = tmp_path / "vBRS_bswmd.arxml"
    def_file.write_text(BSWMD_XML, encoding="utf-8")
    module_def = EcucDefParser().parse_module_def_file(def_file)

    mgr = ConfigurationManager(module_def)
    general = mgr.create_container_instance(module_def.containers["vBRSGeneral"], instance_name="vBRSGeneral")
    two_lines = "USER_OBJ += custom.o\nUSER_INC += -I$(ROOT)/inc"
    mgr.set_parameter_value(general, "vBRSMakefileUserCode", two_lines)

    stored = general.parameter_values["vBRSMakefileUserCode"]
    assert stored.value == two_lines
    assert stored.dest_type == "ECUC-MULTILINE-STRING-PARAM-DEF"

    saved = tmp_path / "vBRS_saved.arxml"
    EcucValueSerializer().serialize_to_file(mgr.configuration, saved)
    (reloaded,) = ArxmlParser().parse_all_module_configurations(etree.parse(str(saved)).getroot())
    assert reloaded.containers[0].parameter_values["vBRSMakefileUserCode"].value == two_lines


def test_xdm_multiline_string_preserves_newlines(tmp_path: Path):
    xdm = tmp_path / "vBRS.xdm"
    xdm.write_text(
        """<?xml version="1.0" encoding="UTF-8"?>
<datamodel version="7.0"
           xmlns="http://www.tresos.de/_projects/DataModel2/16/root.xsd"
           xmlns:a="http://www.tresos.de/_projects/DataModel2/16/attribute.xsd"
           xmlns:d="http://www.tresos.de/_projects/DataModel2/06/data.xsd">
  <d:ctr type="AUTOSAR">
    <d:lst type="TOP-LEVEL-PACKAGES">
      <d:ctr name="vBRS" type="AR-PACKAGE">
        <d:lst type="ELEMENTS">
          <d:chc name="vBRS" type="AR-ELEMENT" value="MODULE-CONFIGURATION">
            <d:ctr type="MODULE-CONFIGURATION">
              <a:a name="DEF" value="ASPath:/MICROSAR/vBRS"/>
              <d:ctr name="vBRSGeneral" type="IDENTIFIABLE">
                <d:var name="vBRSMakefileUserCode" type="MULTILINE-STRING" value="FIRST_LINE = 1&#10;SECOND_LINE = 2"/>
              </d:ctr>
            </d:ctr>
          </d:chc>
        </d:lst>
      </d:ctr>
    </d:lst>
  </d:ctr>
</datamodel>
""",
        encoding="utf-8",
    )
    cfg = XdmConfigParser().parse_file(xdm)
    assert cfg is not None
    pv = cfg.containers[0].parameter_values["vBRSMakefileUserCode"]
    assert pv.dest_type == "ECUC-MULTILINE-STRING-PARAM-DEF"
    assert pv.value == "FIRST_LINE = 1\nSECOND_LINE = 2"

