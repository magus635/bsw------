"""A declared definition source wins over optional AUTOSAR exchange copies."""
from autosar_configurator.core.packages.eb_plugin import infer_from_plugin_xml
from autosar_configurator.core.packages.package import ModulePackage
from tests.core.test_eb_import_modes import write_dio_plugin


def test_schema_arxml_definition_excludes_exchange_copy_with_selected_chip(tmp_path):
    plugin = write_dio_plugin(tmp_path / 'Dio')
    manifest = infer_from_plugin_xml(plugin)
    assert manifest.exchange_copies == ['autosar/Dio_THA6206_LFBGA292.arxml']
    assert [pf.path for pf in manifest.files] == ['config/Dio.arxml']
    package = ModulePackage(plugin, manifest)
    assert package.definition_file('THA6206_LFBGA292') == plugin / 'config' / 'Dio.arxml'
    assert (plugin / manifest.exchange_copies[0]).is_file()


def test_arxml_only_plugin_keeps_chip_conditional_definition(tmp_path):
    plugin = write_dio_plugin(tmp_path / 'Dio')
    xml = (plugin / 'plugin.xml').read_text()
    xml = xml.replace('<resource type="xdm" value="config/Dio.arxml"/>', '')
    (plugin / 'plugin.xml').write_text(xml)
    manifest = infer_from_plugin_xml(plugin)
    assert manifest.exchange_copies == []
    assert [pf.chips for pf in manifest.files] == [['THA6206_LFBGA292']]
    assert ModulePackage(plugin, manifest).definition_file('THA6206_LFBGA292') == plugin / 'autosar' / 'Dio_THA6206_LFBGA292.arxml'
