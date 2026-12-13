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
    assert report.module_stats['Dio']['config_source'] == ('eb_mcal' if reuse else 'sip_baseline')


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
