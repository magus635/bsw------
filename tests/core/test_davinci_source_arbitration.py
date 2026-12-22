"""Change C: committed source evidence, not namespace or wrapper name."""
from pathlib import Path
import pytest

from autosar_configurator.core.workspace_manager import WorkspaceManager, WorkspaceProject
from tests.core.test_davinci_project_import_e2e import _create_sample_sip_and_davinci


def _wrapper(dpa, namespace='THA6_AS440_FuSa', component='VendorWrapped'):
    sip = dpa.parents[2]
    path = sip / 'Components' / component / 'BSWMD' / 'Dio.arxml'
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f'''<AUTOSAR><AR-PACKAGES><AR-PACKAGE><SHORT-NAME>{namespace}</SHORT-NAME><ELEMENTS>
<ECUC-MODULE-DEF><SHORT-NAME>Dio</SHORT-NAME><CONTAINERS><ECUC-PARAM-CONF-CONTAINER-DEF>
<SHORT-NAME>DioGeneral</SHORT-NAME></ECUC-PARAM-CONF-CONTAINER-DEF></CONTAINERS></ECUC-MODULE-DEF>
</ELEMENTS></AR-PACKAGE></AR-PACKAGES></AUTOSAR>''')
    return path


def test_eb_commit_happens_before_sip_module_loading(tmp_path, monkeypatch):
    dpa, eb = _create_sample_sip_and_davinci(tmp_path)
    _wrapper(dpa)
    calls = []
    original = WorkspaceProject.add_module_from_package
    def traced(self, pkg, *args, **kwargs):
        calls.append(pkg.manifest.module)
        return original(self, pkg, *args, **kwargs)
    monkeypatch.setattr(WorkspaceProject, 'add_module_from_package', traced)
    project, report = WorkspaceManager().import_davinci_project(dpa, target_dir=tmp_path / 'out', mcal_source_dir=eb)
    assert calls[0] == 'Dio', calls
    assert project.module_entries['Dio'].definition == '/THA6_AS440_FuSa/Dio'
    assert not (project.path.parent / 'modules' / 'davinci' / 'Dio' / 'module.json').exists()
    assert any(item['module'] == 'Dio' for item in report.skipped_mcal_modules)


def test_same_name_different_namespace_is_taken_by_successful_eb(tmp_path):
    dpa, eb = _create_sample_sip_and_davinci(tmp_path)
    _wrapper(dpa, namespace='MICROSAR')
    dpa.write_text(dpa.read_text().replace('/THA6_AS440_FuSa/Dio', '/MICROSAR/Dio'))
    project, report = WorkspaceManager().import_davinci_project(dpa, target_dir=tmp_path / 'out', mcal_source_dir=eb)
    assert project.module_entries['Dio'].definition == '/THA6_AS440_FuSa/Dio'
    assert report.module_stats['Dio']['config_source'] == 'eb_mcal'


def test_failed_eb_does_not_delete_sip_candidate_or_claim_takeover(tmp_path, monkeypatch):
    dpa, eb = _create_sample_sip_and_davinci(tmp_path)
    path = _wrapper(dpa)
    before = path.read_bytes()
    original = WorkspaceProject.add_module_from_package
    def fail(self, pkg, *args, **kwargs):
        if pkg.manifest.module == 'Dio':
            raise ValueError('simulated EB load failure')
        return original(self, pkg, *args, **kwargs)
    monkeypatch.setattr(WorkspaceProject, 'add_module_from_package', fail)
    project, report = WorkspaceManager().import_davinci_project(dpa, target_dir=tmp_path / 'out', mcal_source_dir=eb)
    assert path.read_bytes() == before
    assert 'Dio' not in project.module_managers
    assert any(name == 'Dio' and 'simulated' in error for name, error in report.failed_modules)
    assert not any(item['module'] == 'Dio' and '已改用' in item['reason'] for item in report.skipped_mcal_modules)
    assert (project.path.parent / 'modules' / 'davinci' / 'Dio' / 'module.json').exists()


def test_invalid_eb_directory_does_not_suppress_sip(tmp_path):
    dpa, _eb = _create_sample_sip_and_davinci(tmp_path)
    _wrapper(dpa)
    invalid = tmp_path / 'invalid'
    invalid.mkdir()
    project, report = WorkspaceManager().import_davinci_project(dpa, target_dir=tmp_path / 'out', mcal_source_dir=invalid)
    assert 'Dio' in project.module_managers
    # The fixture has no Dio ECUC file; normal SIP baseline initialization applies.
    assert report.module_stats['Dio']['config_source'] == 'sip_baseline'


@pytest.mark.parametrize('reuse', [True, False])
def test_existing_eb_library_reuse_is_explicit_for_new_modules(tmp_path, reuse):
    dpa, source = _create_sample_sip_and_davinci(tmp_path)
    _wrapper(dpa)
    manager = WorkspaceManager()
    project, loaded, failed = manager.import_eb_project(source, target_dir=tmp_path / 'existing')
    assert 'Dio' in loaded, failed
    project.remove_module('Dio', archive=False)
    project, report = manager.import_davinci_project(dpa, into_project=project,
        reuse_eb_libraries=reuse, on_conflict='auto')
    assert 'Dio' in project.module_managers
    # Removing the module leaves its compatible Active values on disk.
    # Provider selection and the source of the loaded values are independent.
    entry = project.module_entries['Dio']
    assert project.module_libraries[entry.library].kind == ('eb-plugins' if reuse else 'package')
    assert report.module_stats['Dio']['config_source'] == ('eb_mcal' if reuse else 'local_config')
    if not reuse:
        assert project.module_managers['Dio'].loaded_config_path == project.path.parent / entry.config_path
        assert 'Dio' in report.missing_ecuc_files


def test_existing_eb_variants_use_exact_dpa_mapping(tmp_path):
    from tests.core.test_eb_import_modes import write_dio_plugin
    dpa, source = _create_sample_sip_and_davinci(tmp_path)
    manager = WorkspaceManager()
    project, loaded, failed = manager.import_eb_project(source, target_dir=tmp_path / 'existing')
    assert 'Dio' in loaded, failed
    library = project.packages['Dio'].root.parent
    project.remove_module('Dio', archive=False)
    write_dio_plugin(library / 'OtherDio', package='OtherVendor')
    project, report = manager.import_davinci_project(dpa, into_project=project)
    assert project.module_entries['Dio'].definition == '/THA6_AS440_FuSa/Dio'
    assert report.source_decisions['Dio']['status'] == 'committed'
    assert not any(name == 'Dio' for name, _error in report.failed_modules)


def test_unloaded_existing_eb_entry_is_conservatively_preserved(tmp_path):
    dpa, source = _create_sample_sip_and_davinci(tmp_path)
    manager = WorkspaceManager()
    project, loaded, failed = manager.import_eb_project(source, target_dir=tmp_path / 'existing')
    assert 'Dio' in loaded, failed
    entry = project.module_entries['Dio']
    project.module_managers.pop('Dio')
    project, report = manager.import_davinci_project(dpa, into_project=project, mcal_source_dir=source, on_conflict='auto')
    assert project.module_entries['Dio'] is entry
    assert 'Dio' not in project.module_managers
    assert report.source_decisions['Dio']['status'] == 'retained'


def test_failed_replacement_keeps_existing_plugin_files(tmp_path, monkeypatch):
    import shutil
    dpa, source = _create_sample_sip_and_davinci(tmp_path)
    manager = WorkspaceManager()
    project, loaded, failed = manager.import_eb_project(source, target_dir=tmp_path / 'existing')
    assert 'Dio' in loaded, failed
    previous_pkg = project.packages['Dio']
    previous_files = {p: p.read_bytes() for p in previous_pkg.root.rglob('*') if p.is_file()}
    incoming = tmp_path / 'incoming'
    shutil.copytree(source, incoming)
    changed = next(incoming.rglob('Dio.xdm'))
    changed.write_text(changed.read_text().replace('</datamodel>', '<!-- changed incoming source --></datamodel>'))
    original = WorkspaceProject.add_module_from_package
    def fail(self, pkg, *args, **kwargs):
        if pkg.manifest.module == 'Dio':
            raise ValueError('replacement load failed')
        return original(self, pkg, *args, **kwargs)
    monkeypatch.setattr(WorkspaceProject, 'add_module_from_package', fail)
    _result, report = manager.import_davinci_project(dpa, into_project=project,
        mcal_source_dir=incoming, on_conflict='replace')
    assert any(name == 'Dio' and 'replacement load failed' in error for name, error in report.failed_modules)
    assert {p: p.read_bytes() for p in previous_pkg.root.rglob('*') if p.is_file()} == previous_files
    assert project.module_entries['Dio'].definition == previous_pkg.manifest.definition


def test_sip_library_duplicate_definition_is_not_selected_by_dictionary_order(tmp_path):
    from autosar_configurator.core.davinci_importer import SipPackageWriter
    dpa, _source = _create_sample_sip_and_davinci(tmp_path)
    wrapper = _wrapper(dpa)
    library = tmp_path / 'library'
    for directory in ('First', 'Second'):
        SipPackageWriter.write_package('Dio', wrapper.read_bytes(), output_dir=library, package_dir_name=directory)
    project, report = WorkspaceManager().import_davinci_project(dpa, target_dir=tmp_path / 'out', sip_library_dir=library)
    assert 'Dio' not in project.module_managers
    assert any(name == 'Dio' and 'Ambiguous SIP' in error for name, error in report.failed_modules)


def test_eb_confirmation_rejection_preserves_sip_candidate(tmp_path):
    dpa, source = _create_sample_sip_and_davinci(tmp_path)
    _wrapper(dpa)
    plugin = next(source.rglob('plugin.xml')).parent
    pre = plugin / 'config' / 'Dio_Pre.arxml'
    from tests.core.test_epc_source_ambiguity import _values
    _values(pre, definition='/THA6_AS440_FuSa/Dio', name='Dio_Pre', container='DioGeneral', value=0)
    pre.write_text(pre.read_text().replace('<SHORT-NAME>Active</SHORT-NAME>', '<SHORT-NAME>Pre</SHORT-NAME>')
        .replace('/Dio/C/P', '/Dio/DioGeneral/DioDevErrorDetect').replace('/Dio/C', '/Dio/DioGeneral'))
    xml = plugin / 'plugin.xml'
    xml.write_text(xml.read_text().replace('</schema>', '<resource id="Pre" type="xdm" value="config/Dio_Pre.arxml"/><preconfig resourceId="Pre" path="ASPath:/Pre/Dio_Pre"/></schema>'))
    project, report = WorkspaceManager().import_davinci_project(dpa, target_dir=tmp_path / 'out', mcal_source_dir=source, confirm=lambda *_: False)
    assert 'Dio' in report.rejected_modules
    assert 'Dio' not in project.module_managers
    assert (project.path.parent / 'modules' / 'davinci' / 'Dio' / 'module.json').is_file()


def test_late_sip_baseline_reference_uses_existing_eb_provider(tmp_path):
    from lxml import etree
    dpa, source = _create_sample_sip_and_davinci(tmp_path)
    manager = WorkspaceManager()
    project, loaded, failed = manager.import_eb_project(source, target_dir=tmp_path / 'existing')
    assert 'Dio' in loaded, failed
    project.remove_module('Dio', archive=False)
    root = etree.parse(str(dpa)).getroot()
    for node in root.findall('.//ModuleDefinitionMapping[@ModuleConfigName="Dio"]'):
        node.getparent().remove(node)
    for node in root.findall('.//Splitter'):
        if node.find('Module[@Name="Dio"]') is not None:
            node.getparent().remove(node)
    dpa.write_bytes(etree.tostring(root))
    (dpa.parent / 'Config' / 'ECUC' / 'MyApp_Com_ecuc.arxml').unlink()
    pre = dpa.parents[2] / 'Components' / 'Com' / 'BSWMD' / 'Com_Pre.arxml'
    pre.write_text('''<AUTOSAR><AR-PACKAGES><AR-PACKAGE><SHORT-NAME>MICROSAR</SHORT-NAME><ELEMENTS>
<ECUC-MODULE-CONFIGURATION-VALUES><SHORT-NAME>Com_Pre</SHORT-NAME><DEFINITION-REF>/MICROSAR/Com</DEFINITION-REF>
<CONTAINERS><ECUC-CONTAINER-VALUE><SHORT-NAME>ComMainFunction</SHORT-NAME><DEFINITION-REF>/MICROSAR/Com/ComMainFunction</DEFINITION-REF>
<REFERENCE-VALUES><ECUC-REFERENCE-VALUE><DEFINITION-REF>/MICROSAR/Com/ComMainFunction/ComTaskRef</DEFINITION-REF>
<VALUE-REF>/ActiveEcuC/Dio</VALUE-REF></ECUC-REFERENCE-VALUE></REFERENCE-VALUES></ECUC-CONTAINER-VALUE></CONTAINERS>
</ECUC-MODULE-CONFIGURATION-VALUES></ELEMENTS></AR-PACKAGE></AR-PACKAGES></AUTOSAR>''')
    project, report = manager.import_davinci_project(dpa, into_project=project, confirm=lambda *_: True)
    assert 'Dio' in project.module_managers
    assert report.module_stats['Dio']['config_source'] == 'eb_mcal'
    assert any(row['module'] == 'Dio' for row in report.autoloaded_modules)


def test_resource_only_plugin_is_loaded_without_a_module_name_prefix(tmp_path):
    dpa, source = _create_sample_sip_and_davinci(tmp_path)
    resource = next(source.rglob('plugin.xml')).parent.parent / 'GlobalHardware' / 'resource'
    resource.mkdir(parents=True)
    (resource / 'CortexR52_THA6206_LFBGA292.properties').write_text('Dio.GlobalHardwareKey: 17\n')
    project, report = WorkspaceManager().import_davinci_project(dpa, target_dir=tmp_path / 'out', mcal_source_dir=source)
    assert project.selected_chip == 'THA6206_LFBGA292'
    assert project.ecu_resources['Dio.GlobalHardwareKey'] == 17
    reloaded, failed = WorkspaceManager().load_project(project.path)
    assert not failed
    assert reloaded.ecu_resources['Dio.GlobalHardwareKey'] == 17


def test_incoming_library_does_not_nest_inside_its_own_source(tmp_path):
    from autosar_configurator.core import eb_import, project_paths
    from autosar_configurator.core.davinci_source_resolution import incoming_eb_directory
    from tests.core.test_eb_import_modes import write_dio_plugin
    project = WorkspaceManager().create_project('p', tmp_path / 'p.dpa', format_version=8)
    source = project_paths.module_source_dir(project, project_paths.MODULE_SOURCE_EB)
    write_dio_plugin(source / 'Dio')
    survey = eb_import.survey_plugins(source)
    first = incoming_eb_directory(project, survey, True, source)
    assert source not in first.parents
    first.mkdir(parents=True)
    (first / 'staged.txt').write_text('output must not change the input digest')
    assert incoming_eb_directory(project, survey, True, source) == first


def test_manual_and_custom_template_packages_are_not_prunable(tmp_path):
    import json
    from autosar_configurator.core.davinci_source_resolution import generated_package_removable
    manifest = tmp_path / 'module.json'
    manifest.write_text(json.dumps({'module': 'Dio'}))
    assert not generated_package_removable(tmp_path)
    manifest.write_text(json.dumps({'module': 'Dio', 'origin': {'source': 'davinci'}}))
    assert generated_package_removable(tmp_path)
    custom = tmp_path / 'user.c'
    custom.write_text('/* user-maintained code */')
    assert not generated_package_removable(tmp_path)
    custom.unlink()
    (tmp_path / 'templates').mkdir()
    assert not generated_package_removable(tmp_path)


def test_definition_filter_preserves_other_same_name_definition(tmp_path):
    from autosar_configurator.core.davinci_importer import SipFile, SipScanner
    from autosar_configurator.core.davinci_source_resolution import filter_sip_definitions
    path = tmp_path / 'mixed.arxml'
    data = b'''<AUTOSAR><AR-PACKAGES><AR-PACKAGE><SHORT-NAME>A</SHORT-NAME><ELEMENTS><ECUC-MODULE-DEF><SHORT-NAME>Dio</SHORT-NAME></ECUC-MODULE-DEF></ELEMENTS></AR-PACKAGE><AR-PACKAGE><SHORT-NAME>B</SHORT-NAME><ELEMENTS><ECUC-MODULE-DEF><SHORT-NAME>Dio</SHORT-NAME></ECUC-MODULE-DEF><BSW-IMPLEMENTATION><SHORT-NAME>Shared_Impl</SHORT-NAME></BSW-IMPLEMENTATION></ELEMENTS></AR-PACKAGE></AR-PACKAGES></AUTOSAR>'''
    files = filter_sip_definitions([SipFile(path, 'Dio', data)], {'/A/Dio'})
    assert len(files) == 1
    meta = SipScanner._extract_file_partition_meta(files[0])
    assert meta['def_paths'] == ['/B/Dio']
    assert b'Shared_Impl' in files[0].content


def _add_sip_and_dpa_ecuc(dpa: Path):
    sip = dpa.parents[2]
    bswmd = sip / 'Components' / 'EcuC' / 'BSWMD'
    bswmd.mkdir(parents=True, exist_ok=True)
    (bswmd / 'EcuC_bswmd.arxml').write_text('''<?xml version="1.0" encoding="UTF-8"?>
<AUTOSAR xmlns="http://autosar.org/schema/r4.0">
  <AR-PACKAGES><AR-PACKAGE><SHORT-NAME>MICROSAR</SHORT-NAME><ELEMENTS>
    <ECUC-MODULE-DEF><SHORT-NAME>EcuC</SHORT-NAME><CONTAINERS>
      <ECUC-PARAM-CONF-CONTAINER-DEF><SHORT-NAME>EcucPduCollection</SHORT-NAME>
        <SUB-CONTAINERS><ECUC-PARAM-CONF-CONTAINER-DEF><SHORT-NAME>Pdu</SHORT-NAME>
          <LOWER-MULTIPLICITY>0</LOWER-MULTIPLICITY><UPPER-MULTIPLICITY-INFINITE>true</UPPER-MULTIPLICITY-INFINITE>
          <PARAMETERS><ECUC-INTEGER-PARAM-DEF><SHORT-NAME>PduLength</SHORT-NAME></ECUC-INTEGER-PARAM-DEF></PARAMETERS>
        </ECUC-PARAM-CONF-CONTAINER-DEF></SUB-CONTAINERS>
      </ECUC-PARAM-CONF-CONTAINER-DEF>
    </CONTAINERS></ECUC-MODULE-DEF>
  </ELEMENTS></AR-PACKAGE></AR-PACKAGES>
</AUTOSAR>''', encoding='utf-8')
    ecuc_file = dpa.parent / 'Config' / 'ECUC' / 'MyApp_EcuC_ecuc.arxml'
    ecuc_file.write_text('''<?xml version="1.0" encoding="UTF-8"?>
<AUTOSAR xmlns="http://autosar.org/schema/r4.0">
  <AR-PACKAGES><AR-PACKAGE><SHORT-NAME>ActiveEcuC</SHORT-NAME><ELEMENTS>
    <ECUC-MODULE-CONFIGURATION-VALUES><SHORT-NAME>EcuC</SHORT-NAME>
      <DEFINITION-REF DEST="ECUC-MODULE-DEF">/MICROSAR/EcuC</DEFINITION-REF>
      <CONTAINERS><ECUC-CONTAINER-VALUE><SHORT-NAME>EcucPduCollection</SHORT-NAME>
        <DEFINITION-REF DEST="ECUC-PARAM-CONF-CONTAINER-DEF">/MICROSAR/EcuC/EcucPduCollection</DEFINITION-REF>
        <SUB-CONTAINERS><ECUC-CONTAINER-VALUE><SHORT-NAME>Pdu_0</SHORT-NAME>
          <DEFINITION-REF DEST="ECUC-PARAM-CONF-CONTAINER-DEF">/MICROSAR/EcuC/EcucPduCollection/Pdu</DEFINITION-REF>
          <PARAMETER-VALUES><ECUC-NUMERICAL-PARAM-VALUE>
            <DEFINITION-REF DEST="ECUC-INTEGER-PARAM-DEF">/MICROSAR/EcuC/EcucPduCollection/Pdu/PduLength</DEFINITION-REF>
            <VALUE>8</VALUE>
          </ECUC-NUMERICAL-PARAM-VALUE></PARAMETER-VALUES>
        </ECUC-CONTAINER-VALUE></SUB-CONTAINERS>
      </ECUC-CONTAINER-VALUE></CONTAINERS>
    </ECUC-MODULE-CONFIGURATION-VALUES>
  </ELEMENTS></AR-PACKAGE></AR-PACKAGES>
</AUTOSAR>''', encoding='utf-8')
    text = dpa.read_text(encoding='utf-8')
    text = text.replace('</ModuleDefinitionMappings>', '  <ModuleDefinitionMapping ModuleConfigName="EcuC" ModuleDefinitionRef="/MICROSAR/EcuC"/>\n    </ModuleDefinitionMappings>')
    text = text.replace('</EcucSplitter>', '  <Splitter File=".\\Config\\ECUC\\MyApp_EcuC_ecuc.arxml"><Module Name="EcuC"/></Splitter>\n  </EcucSplitter>')
    dpa.write_text(text, encoding='utf-8')


def _add_empty_eb_ecuc_stub(plugins_dir: Path):
    stub = plugins_dir / 'Ecuc_THA6_AS440'
    (stub / 'config').mkdir(parents=True, exist_ok=True)
    (stub / 'plugin.xml').write_text('''<?xml version="1.0" encoding="UTF-8"?>
<plugin>
  <extension point="dreisoft.tresos.launcher2.plugin.module" id="Ecuc_THA6_AS440">
    <module id="Ecuc_THA6_AS440" label="EcuC" swVersionMajor="1" swVersionMinor="0" swVersionPatch="0"/>
  </extension>
  <extension point="dreisoft.tresos.launcher2.plugin.configuration" id="Ecuc_Config">
    <configuration moduleId="Ecuc_THA6_AS440">
      <schema><resource type="xdm" value="config/EcuC.xdm"/></schema>
      <data><schemaNode path="ASPath:/THA6_AS440_FuSa/EcuC"/></data>
    </configuration>
  </extension>
</plugin>''', encoding='utf-8')
    (stub / 'config' / 'EcuC.xdm').write_text('''<?xml version="1.0"?>
<datamodel version="7.0" xmlns="http://www.tresos.de/_projects/DataModel2/16/root.xsd"
           xmlns:a="http://www.tresos.de/_projects/DataModel2/16/attribute.xsd"
           xmlns:v="http://www.tresos.de/_projects/DataModel2/06/schema.xsd"
           xmlns:d="http://www.tresos.de/_projects/DataModel2/06/data.xsd">
  <d:ctr type="AUTOSAR" factory="autosar">
    <d:lst type="TOP-LEVEL-PACKAGES"><d:ctr name="THA6_AS440_FuSa" type="AR-PACKAGE">
      <d:lst type="ELEMENTS"><d:chc name="EcuC" type="AR-ELEMENT" value="MODULE-DEF">
        <d:ctr type="MODULE-DEF"><d:ctr name="EcucPduCollection" type="IDENTIFIABLE"/></d:ctr>
      </d:chc></d:lst>
    </d:ctr></d:lst>
  </d:ctr>
</datamodel>''', encoding='utf-8')


def test_single_shot_davinci_with_empty_eb_ecuc_stub_preserves_davinci_ecuc(tmp_path):
    dpa, eb = _create_sample_sip_and_davinci(tmp_path)
    _add_sip_and_dpa_ecuc(dpa)
    _add_empty_eb_ecuc_stub(eb / 'Def' / 'plugins')
    project, report = WorkspaceManager().import_davinci_project(dpa, target_dir=tmp_path / 'out', mcal_source_dir=eb)
    assert report.module_stats['Dio']['config_source'] == 'eb_mcal'
    assert report.module_stats['EcuC']['config_source'] == 'davinci_ecuc'
    assert project.module_entries['EcuC'].definition == '/MICROSAR/EcuC'
    assert 'EcucPduCollection' in [c.short_name for c in project.module_managers['EcuC'].configuration.containers]


def test_reuse_eb_library_with_unloaded_empty_ecuc_stub_preserves_davinci_ecuc(tmp_path):
    dpa, eb = _create_sample_sip_and_davinci(tmp_path)
    _add_sip_and_dpa_ecuc(dpa)
    _add_empty_eb_ecuc_stub(eb / 'Def' / 'plugins')
    manager = WorkspaceManager()
    project, loaded, failed = manager.import_eb_project(eb, target_dir=tmp_path / 'existing')
    assert 'Dio' in loaded and not failed
    if 'EcuC' in project.module_managers:
        project.remove_module('EcuC', archive=False)
    project, report = manager.import_davinci_project(dpa, into_project=project, reuse_eb_libraries=True, on_conflict='auto')
    assert report.module_stats['EcuC']['config_source'] == 'davinci_ecuc'
    assert project.module_entries['EcuC'].definition == '/MICROSAR/EcuC'
    assert 'EcucPduCollection' in [c.short_name for c in project.module_managers['EcuC'].configuration.containers]


def test_ambiguous_eb_plugin_with_resource_dir_does_not_bypass_preflight(tmp_path):
    from tests.core.test_eb_import_modes import write_dio_plugin
    dpa, eb = _create_sample_sip_and_davinci(tmp_path)
    for epc_file in eb.rglob('Dio.epc'):
        epc_file.unlink()
    plugins_dir = eb / 'Def' / 'plugins'
    dio_a = plugins_dir / 'Dio_THA6_AS440'
    (dio_a / 'resource').mkdir()
    (dio_a / 'resource' / 'CortexR52_THA6206_LFBGA292.properties').write_text('Dio.Dummy: 1\n')
    write_dio_plugin(plugins_dir / 'Dio_Alt', package='AltVendor')
    project, report = WorkspaceManager().import_davinci_project(dpa, target_dir=tmp_path / 'out', mcal_source_dir=eb)
    assert 'Dio' not in project.module_managers
    assert any(name == 'Dio' and 'Ambiguous EB MCAL' in err for name, err in report.failed_modules)


def test_all_failed_incoming_eb_staging_library_is_cleaned_up(tmp_path, monkeypatch):
    dpa, eb = _create_sample_sip_and_davinci(tmp_path)
    manager = WorkspaceManager()
    project, loaded, failed = manager.import_eb_project(eb, target_dir=tmp_path / 'existing')
    assert 'Dio' in loaded and not failed
    original = WorkspaceProject.add_module_from_package
    def fail(self, pkg, *args, **kwargs):
        if pkg.manifest.module == 'Dio':
            raise ValueError('simulated incoming EB failure')
        return original(self, pkg, *args, **kwargs)
    monkeypatch.setattr(WorkspaceProject, 'add_module_from_package', fail)
    _project, report = manager.import_davinci_project(dpa, into_project=project, mcal_source_dir=eb, on_conflict='replace')
    assert any(name == 'Dio' and 'simulated incoming EB failure' in err for name, err in report.failed_modules)
    assert not any('eb_incoming_' in lib.path for lib in project.module_libraries)
    modules_dir = project.path.parent / 'modules'
    assert not list(modules_dir.glob('eb_incoming_*'))


def test_missing_sip_root_fails_before_mutating_existing_project(tmp_path):
    import shutil
    dpa, eb = _create_sample_sip_and_davinci(tmp_path)
    manager = WorkspaceManager()
    existing, loaded, failed = manager.import_eb_project(eb, target_dir=tmp_path / 'existing')
    assert 'Dio' in loaded and not failed
    bad_root = tmp_path / 'missing_sip_case'
    shutil.copytree(dpa.parents[2], bad_root)
    bad_dpa = bad_root / 'Applications' / 'MyApp' / 'MyApp.dpa'
    bad_dpa.write_text(bad_dpa.read_text(encoding='utf-8').replace('.\\..\\..', 'MissingSipDir'), encoding='utf-8')
    shutil.rmtree(bad_root / 'Components')
    shutil.rmtree(bad_root / 'DemoComponents', ignore_errors=True)
    before_libs = list(existing.module_libraries)
    before_entries = dict(existing.module_entries)
    before_managers = set(existing.module_managers)
    before_files = {p.relative_to(existing.path.parent).as_posix(): p.read_bytes()
                    for p in existing.path.parent.rglob('*') if p.is_file()}
    with pytest.raises(FileNotFoundError):
        manager.import_davinci_project(bad_dpa, into_project=existing, mcal_source_dir=eb)
    assert list(existing.module_libraries) == before_libs
    assert dict(existing.module_entries) == before_entries
    assert set(existing.module_managers) == before_managers
    assert {p.relative_to(existing.path.parent).as_posix(): p.read_bytes()
            for p in existing.path.parent.rglob('*') if p.is_file()} == before_files


def test_unresolved_chip_import_still_populates_available_chips(tmp_path):
    dpa, eb = _create_sample_sip_and_davinci(tmp_path)
    res_dir = eb / 'Def' / 'plugins' / 'Resource_THA6' / 'resource'
    res_dir.mkdir(parents=True)
    (res_dir / 'CortexR52_THA6206_LFBGA292.properties').write_text('Port.PinA: 1\n')
    (res_dir / 'CortexR52_THA6206_BGA999.properties').write_text('Port.PinB: 2\n')
    dpa.write_text(
        dpa.read_text(encoding='utf-8')
        .replace('UUID="UUID-THA6206"', 'UUID="UNKNOWN-UUID"')
        .replace('Tongxin_THA6206', 'Vendor_THA6206'),
        encoding='utf-8',
    )
    mapping = dpa.parents[2] / 'Components' / 'Os' / 'GeneratorMsr' / 'DerivativeMapping_Os.xml'
    mapping.write_text(mapping.read_text(encoding='utf-8').replace('UUID-THA6206', 'UNKNOWN-UUID'))
    project, _report = WorkspaceManager().import_davinci_project(dpa, target_dir=tmp_path / 'out', mcal_source_dir=eb)
    assert project.selected_chip is None
    assert 'THA6206_LFBGA292' in project.available_chips
    assert 'THA6206_BGA999' in project.available_chips


def test_mcal_sync_metadata_archives_without_mcal_prefix_or_bsw_segment(tmp_path):
    from autosar_configurator.core.davinci_importer import DaVinciImportReport, DaVinciProjectImporter

    sip_root = tmp_path / 'SIP'
    comp_settings = sip_root / 'Components' / 'VendorDriver' / 'GeneratorMsr' / 'Settings_VendorDriver.xml'
    comp_settings.parent.mkdir(parents=True)
    comp_settings.write_text('<Settings><Synchronization/></Settings>', encoding='utf-8')

    demo_settings = sip_root / 'DemoComponents' / 'DemoDriver' / 'GeneratorMsr' / 'Settings_DemoDriver.xml'
    demo_settings.parent.mkdir(parents=True)
    demo_settings.write_text('<Settings><Synchronization/></Settings>', encoding='utf-8')

    non_sync_settings = sip_root / 'Components' / 'Plain' / 'GeneratorMsr' / 'Settings_Plain.xml'
    non_sync_settings.parent.mkdir(parents=True)
    non_sync_settings.write_text('<Settings/>', encoding='utf-8')

    tp_schm = sip_root / 'ThirdParty' / 'VendorMcalPkg' / 'inc' / 'SchM' / 'SchM_Port.h'
    tp_schm.parent.mkdir(parents=True)
    tp_schm.write_text('/* SchM_Port */', encoding='utf-8')

    tp_schm_type = tp_schm.parent / 'SchM_Port_Type.h'
    tp_schm_type.write_text('/* Type */', encoding='utf-8')

    system_dir = tmp_path / 'system'
    report = DaVinciImportReport(
        source_dpa=str(tmp_path / 'Project.dpa'),
        target_project='Project',
        project_file=str(tmp_path / 'Project.dpa'),
    )

    DaVinciProjectImporter._archive_mcal_sync_metadata(sip_root, None, system_dir, report)

    assert (system_dir / 'McalSettings' / 'Settings_VendorDriver.xml').is_file()
    assert (system_dir / 'McalSettings' / 'Settings_DemoDriver.xml').is_file()
    assert not (system_dir / 'McalSettings' / 'Settings_Plain.xml').exists()
    assert (system_dir / 'McalSchM' / 'SchM_Port.h').is_file()
    assert not (system_dir / 'McalSchM' / 'SchM_Port_Type.h').exists()
    assert 'McalSettings/Settings_VendorDriver.xml' in report.external_model_files
    assert 'McalSettings/Settings_DemoDriver.xml' in report.external_model_files
    assert 'McalSchM/SchM_Port.h' in report.external_model_files


def _setup_dual_vendor_wdg_case(tmp_path: Path, *, with_pre: bool = False, with_epc: bool = True, include_wdg_core0: bool = True, with_fusa_bswmd: bool = False):
    from tests.core.test_davinci_project_import_e2e import _write_simple_bswmd, _write_simple_eb_plugin

    dpa, eb_root = _create_sample_sip_and_davinci(tmp_path)
    sip = dpa.parents[2]
    _write_simple_bswmd(
        sip / 'Components' / 'Wdg_30_Sbc' / 'BSWMD' / 'Wdg_bswmd.arxml',
        ('MICROSAR', 'Wdg_30_Sbc'),
        'Wdg',
        'WdgGeneral',
    )
    if with_fusa_bswmd:
        _write_simple_bswmd(
            sip / 'Components' / 'Wdg_FuSa' / 'BSWMD' / 'Wdg_bswmd.arxml',
            ('THA6_AS440_FuSa',),
            'Wdg',
            'WdgGeneral',
        )
    plugins_dir = next(eb_root.rglob('plugin.xml')).parent.parent
    _write_simple_eb_plugin(
        plugins_dir,
        'Wdg_THA6206',
        'THA6_AS440_FuSa',
        'Wdg',
        'WdgGeneral',
        epc_container='WdgGeneral' if with_epc else None,
    )
    if with_pre:
        plugin = plugins_dir / 'Wdg_THA6206'
        pre = plugin / 'config' / 'Wdg_Pre.arxml'
        pre.write_text('''<?xml version="1.0" encoding="UTF-8"?>
<AUTOSAR xmlns="http://autosar.org/schema/r4.0">
  <AR-PACKAGES><AR-PACKAGE><SHORT-NAME>Pre</SHORT-NAME><ELEMENTS>
    <ECUC-MODULE-CONFIGURATION-VALUES>
      <SHORT-NAME>Wdg_Pre</SHORT-NAME>
      <DEFINITION-REF DEST="ECUC-MODULE-DEF">/THA6_AS440_FuSa/Wdg</DEFINITION-REF>
      <CONTAINERS>
        <ECUC-CONTAINER-VALUE>
          <SHORT-NAME>WdgGeneral</SHORT-NAME>
          <DEFINITION-REF DEST="ECUC-PARAM-CONF-CONTAINER-DEF">/THA6_AS440_FuSa/Wdg/WdgGeneral</DEFINITION-REF>
        </ECUC-CONTAINER-VALUE>
      </CONTAINERS>
    </ECUC-MODULE-CONFIGURATION-VALUES>
  </ELEMENTS></AR-PACKAGE></AR-PACKAGES>
</AUTOSAR>''', encoding='utf-8')
        xml = plugin / 'plugin.xml'
        xml.write_text(
            xml.read_text(encoding='utf-8').replace(
                '</schema>',
                '<resource id="Pre" type="xdm" value="config/Wdg_Pre.arxml"/>'
                '<preconfig resourceId="Pre" path="ASPath:/Pre/Wdg_Pre"/></schema>',
            ),
            encoding='utf-8',
        )
    ecuc_dir = dpa.parent / 'Config' / 'ECUC'
    mappings = []
    splitters = []
    if include_wdg_core0:
        (ecuc_dir / 'MyApp_Wdg_ecuc.arxml').write_text('''<?xml version="1.0" encoding="UTF-8"?>
<AUTOSAR xmlns="http://autosar.org/schema/r4.0">
  <AR-PACKAGES><AR-PACKAGE><SHORT-NAME>ActiveEcuC</SHORT-NAME><ELEMENTS>
    <ECUC-MODULE-CONFIGURATION-VALUES>
      <SHORT-NAME>Wdg</SHORT-NAME>
      <DEFINITION-REF DEST="ECUC-MODULE-DEF">/MICROSAR/Wdg_30_Sbc/Wdg</DEFINITION-REF>
      <CONTAINERS>
        <ECUC-CONTAINER-VALUE>
          <SHORT-NAME>WdgGeneral_Core0</SHORT-NAME>
          <DEFINITION-REF DEST="ECUC-PARAM-CONF-CONTAINER-DEF">/MICROSAR/Wdg_30_Sbc/Wdg/WdgGeneral</DEFINITION-REF>
        </ECUC-CONTAINER-VALUE>
      </CONTAINERS>
    </ECUC-MODULE-CONFIGURATION-VALUES>
  </ELEMENTS></AR-PACKAGE></AR-PACKAGES>
</AUTOSAR>''', encoding='utf-8')
        mappings.append('  <ModuleDefinitionMapping ModuleConfigName="Wdg" ModuleDefinitionRef="/MICROSAR/Wdg_30_Sbc/Wdg"/>')
        splitters.append('  <Splitter File=".\\Config\\ECUC\\MyApp_Wdg_ecuc.arxml"><Module Name="Wdg"/></Splitter>')
    (ecuc_dir / 'MyApp_Wdg_001_ecuc.arxml').write_text('''<?xml version="1.0" encoding="UTF-8"?>
<AUTOSAR xmlns="http://autosar.org/schema/r4.0">
  <AR-PACKAGES><AR-PACKAGE><SHORT-NAME>ActiveEcuC</SHORT-NAME><ELEMENTS>
    <ECUC-MODULE-CONFIGURATION-VALUES>
      <SHORT-NAME>Wdg_001</SHORT-NAME>
      <DEFINITION-REF DEST="ECUC-MODULE-DEF">/THA6_AS440_FuSa/Wdg</DEFINITION-REF>
      <CONTAINERS>
        <ECUC-CONTAINER-VALUE>
          <SHORT-NAME>WdgGeneral_Core1</SHORT-NAME>
          <DEFINITION-REF DEST="ECUC-PARAM-CONF-CONTAINER-DEF">/THA6_AS440_FuSa/Wdg/WdgGeneral</DEFINITION-REF>
        </ECUC-CONTAINER-VALUE>
      </CONTAINERS>
    </ECUC-MODULE-CONFIGURATION-VALUES>
  </ELEMENTS></AR-PACKAGE></AR-PACKAGES>
</AUTOSAR>''', encoding='utf-8')
    mappings.append('  <ModuleDefinitionMapping ModuleConfigName="Wdg_001" ModuleDefinitionRef="/THA6_AS440_FuSa/Wdg"/>')
    splitters.append('  <Splitter File=".\\Config\\ECUC\\MyApp_Wdg_001_ecuc.arxml"><Module Name="Wdg_001"/></Splitter>')
    dpa_text = dpa.read_text(encoding='utf-8')
    dpa_text = dpa_text.replace(
        '</ModuleDefinitionMappings>',
        '\n'.join(mappings) + '\n    </ModuleDefinitionMappings>',
    ).replace(
        '</EcucSplitter>',
        '\n'.join(splitters) + '\n  </EcucSplitter>',
    )
    dpa.write_text(dpa_text, encoding='utf-8')
    values_dir = plugins_dir.parent / 'epc_values' if with_epc else None
    return dpa, plugins_dir, values_dir


def test_failed_eb_replacement_of_davinci_instance_removes_half_import_and_restores_backup(tmp_path, monkeypatch):
    from autosar_configurator.core import project_paths
    from autosar_configurator.core.baseline import session as baseline_session

    dpa, plugins_dir, values_dir = _setup_dual_vendor_wdg_case(
        tmp_path, with_pre=True, with_fusa_bswmd=True
    )
    manager = WorkspaceManager()
    project, _ = manager.import_davinci_project(dpa, target_dir=tmp_path / 'existing')
    assert 'Wdg' in project.module_managers and 'Wdg_001' in project.module_managers
    prev_wdg_def = project.module_entries['Wdg'].definition
    prev_wdg_containers = [c.short_name for c in project.module_managers['Wdg'].configuration.containers]
    prev_wdg_001_entry = project.module_entries['Wdg_001']
    prev_wdg_001_containers = [c.short_name for c in project.module_managers['Wdg_001'].configuration.containers]
    prev_wdg_001_prov = dict(project.module_provenance['Wdg_001'])
    cfg_path = project_paths.config_file(project, 'Wdg_001')
    base_snap = baseline_session.base_snapshot_path(project, 'Wdg_001')
    base_layers = baseline_session.base_layers_path(project, 'Wdg_001')
    prev_cfg = cfg_path.read_bytes()
    base_snap.parent.mkdir(parents=True, exist_ok=True)
    base_snap.write_text('<!-- original-baseline -->', encoding='utf-8')
    prev_base = base_snap.read_bytes()
    prev_layers = base_layers.read_bytes() if base_layers.is_file() else None

    original = WorkspaceProject.add_module_from_package

    def fail_after_register(self, pkg, *args, **kwargs):
        mgr = original(self, pkg, *args, **kwargs)
        if kwargs.get('instance_name') == 'Wdg_001':
            raise ValueError('simulated Wdg_001 failure after registration')
        return mgr

    monkeypatch.setattr(WorkspaceProject, 'add_module_from_package', fail_after_register)
    project, report = manager.import_davinci_project(
        dpa,
        into_project=project,
        eb_plugins_dir=plugins_dir,
        eb_values_dir=values_dir,
        on_conflict='replace',
        confirm=lambda *_: True,
    )
    assert project.module_entries['Wdg'].definition == prev_wdg_def
    assert [c.short_name for c in project.module_managers['Wdg'].configuration.containers] == prev_wdg_containers
    assert project.module_entries['Wdg_001'] == prev_wdg_001_entry
    assert [c.short_name for c in project.module_managers['Wdg_001'].configuration.containers] == prev_wdg_001_containers
    assert project.module_libraries[project.module_entries['Wdg_001'].library].kind == 'package'
    assert project.module_provenance['Wdg_001'] == prev_wdg_001_prov
    assert cfg_path.read_bytes() == prev_cfg
    assert base_snap.read_bytes() == prev_base
    assert (base_layers.read_bytes() if base_layers.is_file() else None) == prev_layers
    assert any(name == 'Wdg_001' and 'simulated Wdg_001 failure' in err for name, err in report.failed_modules)
    assert not any(name == 'Wdg' for name, _err in report.failed_modules)
    assert report.source_decisions['Wdg_001']['status'] == 'failed'


def test_rejected_eb_merge_on_existing_davinci_instance_restores_target(tmp_path):
    from autosar_configurator.core import project_paths

    dpa, plugins_dir, values_dir = _setup_dual_vendor_wdg_case(
        tmp_path, with_pre=True, with_fusa_bswmd=True
    )
    manager = WorkspaceManager()
    project, _ = manager.import_davinci_project(dpa, target_dir=tmp_path / 'existing')
    prev_wdg_def = project.module_entries['Wdg'].definition
    prev_wdg_containers = [c.short_name for c in project.module_managers['Wdg'].configuration.containers]
    prev_wdg_001_entry = project.module_entries['Wdg_001']
    prev_wdg_001_containers = [c.short_name for c in project.module_managers['Wdg_001'].configuration.containers]
    prev_wdg_001_prov = dict(project.module_provenance['Wdg_001'])
    cfg_path = project_paths.config_file(project, 'Wdg_001')
    prev_cfg = cfg_path.read_bytes()

    project, report = manager.import_davinci_project(
        dpa,
        into_project=project,
        eb_plugins_dir=plugins_dir,
        eb_values_dir=values_dir,
        on_conflict='replace',
        confirm=lambda *_: False,
    )
    assert project.module_entries['Wdg'].definition == prev_wdg_def
    assert [c.short_name for c in project.module_managers['Wdg'].configuration.containers] == prev_wdg_containers
    assert project.module_entries['Wdg_001'] == prev_wdg_001_entry
    assert [c.short_name for c in project.module_managers['Wdg_001'].configuration.containers] == prev_wdg_001_containers
    assert project.module_libraries[project.module_entries['Wdg_001'].library].kind == 'package'
    assert project.module_provenance['Wdg_001'] == prev_wdg_001_prov
    assert cfg_path.read_bytes() == prev_cfg
    assert 'Wdg_001' in report.rejected_modules
    assert 'Wdg' not in report.rejected_modules
    assert report.source_decisions['Wdg_001']['status'] == 'rejected'


def test_rejected_eb_merge_on_new_davinci_instance_cleans_up_target_and_files(tmp_path):
    from autosar_configurator.core import project_paths
    from autosar_configurator.core.baseline import session as baseline_session

    dpa, plugins_dir, values_dir = _setup_dual_vendor_wdg_case(tmp_path, with_pre=True)
    manager = WorkspaceManager()
    project, report = manager.import_davinci_project(
        dpa,
        target_dir=tmp_path / 'out',
        eb_plugins_dir=plugins_dir,
        eb_values_dir=values_dir,
        confirm=lambda *_: False,
    )
    assert 'Wdg' in project.module_managers
    assert 'Wdg_001' not in project.module_managers
    assert 'Wdg_001' not in project.module_entries
    assert not project_paths.config_file(project, 'Wdg_001').exists()
    assert not baseline_session.base_snapshot_path(project, 'Wdg_001').exists()
    assert not baseline_session.base_layers_path(project, 'Wdg_001').exists()
    assert 'Wdg_001' in report.rejected_modules
    assert 'Wdg' not in report.rejected_modules
    assert report.source_decisions['Wdg_001']['status'] == 'rejected'


def test_keep_policy_and_empty_stub_check_davinci_target_name(tmp_path):
    # Case 1: only Wdg_001 exists (no Wdg) -> policy='keep' must preserve Wdg_001.
    dpa1, plugins1, values1 = _setup_dual_vendor_wdg_case(
        tmp_path / 'only_001', include_wdg_core0=True, with_fusa_bswmd=True
    )
    manager = WorkspaceManager()
    proj1, _ = manager.import_davinci_project(dpa1, target_dir=tmp_path / 'proj1')
    proj1.remove_module('Wdg', archive=False)
    prev_001_entry = proj1.module_entries['Wdg_001']
    proj1, report1 = manager.import_davinci_project(
        dpa1,
        into_project=proj1,
        eb_plugins_dir=plugins1,
        eb_values_dir=values1,
        on_conflict='keep',
    )
    assert proj1.module_entries['Wdg_001'] == prev_001_entry
    assert proj1.module_libraries[proj1.module_entries['Wdg_001'].library].kind == 'package'
    assert 'Wdg_001' not in report1.source_decisions or report1.source_decisions['Wdg_001']['status'] != 'committed'

    # Case 2: only Wdg_001 exists (no Wdg) -> empty EB stub must warn and preserve Wdg_001.
    dpa2, plugins2, _values2 = _setup_dual_vendor_wdg_case(
        tmp_path / 'stub_001', with_pre=False, with_epc=False, include_wdg_core0=True, with_fusa_bswmd=True
    )
    proj2, _ = manager.import_davinci_project(dpa2, target_dir=tmp_path / 'proj2')
    proj2.remove_module('Wdg', archive=False)
    prev_stub_entry = proj2.module_entries['Wdg_001']
    proj2, report2 = manager.import_davinci_project(
        dpa2,
        into_project=proj2,
        eb_plugins_dir=plugins2,
        on_conflict='replace',
    )
    assert proj2.module_entries['Wdg_001'] == prev_stub_entry
    assert any('跳过空 EB 插件 Wdg_001' in w for w in report2.warnings)

    # Case 3: only Wdg (/MICROSAR/Wdg_30_Sbc/Wdg) exists (no Wdg_001) -> policy='keep' must still import Wdg_001.
    dpa3, plugins3, values3 = _setup_dual_vendor_wdg_case(
        tmp_path / 'only_core0', include_wdg_core0=True, with_fusa_bswmd=True
    )
    proj3, _ = manager.import_davinci_project(dpa3, target_dir=tmp_path / 'proj3')
    proj3.remove_module('Wdg_001', archive=False)
    prev_wdg_entry = proj3.module_entries['Wdg']
    proj3, report3 = manager.import_davinci_project(
        dpa3,
        into_project=proj3,
        eb_plugins_dir=plugins3,
        eb_values_dir=values3,
        on_conflict='keep',
    )
    assert proj3.module_entries['Wdg'] == prev_wdg_entry
    assert 'Wdg_001' in proj3.module_managers
    assert proj3.module_libraries[proj3.module_entries['Wdg_001'].library].kind == 'eb-plugins'
    assert report3.source_decisions['Wdg_001']['status'] == 'committed'

    # Case 4: existing EB-backed Wdg_001 with policy='auto' -> retained via target_name in decisions.
    proj3_eb_entry = proj3.module_entries['Wdg_001']
    proj3, report4 = manager.import_davinci_project(
        dpa3,
        into_project=proj3,
        eb_plugins_dir=plugins3,
        eb_values_dir=values3,
        on_conflict='auto',
    )
    assert proj3.module_entries['Wdg_001'] == proj3_eb_entry
    assert report4.source_decisions['Wdg_001']['status'] == 'retained'
