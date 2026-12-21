from lxml import etree

from autosar_configurator.core.parser.arxml_parser import ArxmlParser
from autosar_configurator.core.parser.ecuc_def_parser import EcucDefParser

_XML = (
    '<ECUC-MODULE-DEF xmlns="http://autosar.org/schema/r4.0">'
    "<!-- vendor comment -->"
    "<SHORT-NAME>WdgIf</SHORT-NAME>"
    "</ECUC-MODULE-DEF>"
)


def test_ecuc_def_parser_short_name_skips_comment_nodes():
    element = etree.fromstring(_XML)
    assert EcucDefParser()._get_short_name(element) == "WdgIf"


def test_arxml_parser_short_name_skips_comment_nodes():
    element = etree.fromstring(_XML)
    assert ArxmlParser()._get_short_name(element) == "WdgIf"

