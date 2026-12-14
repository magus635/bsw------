"""Diagnostic discovery must not expand ordinary folder inspection."""
import pytest
from autosar_configurator.core import eb_import
from autosar_configurator.core.davinci_importer import DaVinciProjectImporter
from autosar_configurator.core.packages.eb_plugin import infer_from_plugin_xml
from tests.core.test_eb_import_modes import write_dio_plugin


def test_explicit_discovery_reports_two_roots_but_legacy_inspection_is_safe(tmp_path):
    write_dio_plugin(tmp_path / 'Def' / 'plugins' / 'Dio')
    write_dio_plugin(tmp_path / 'Define' / 'EbPlugins' / 'eclipse' / 'Dio')
    discovery = eb_import.discover_plugins_dirs(tmp_path)
    assert len(discovery.candidates) == 2
    with pytest.raises(ValueError, match='[Aa]mbiguous'):
        DaVinciProjectImporter._locate_eb_plugins_dir(tmp_path)
    assert eb_import.inspect_folder(tmp_path).is_eb_tree


def test_direct_plugin_is_explicitly_supported_without_importing_siblings(tmp_path):
    plugin = write_dio_plugin(tmp_path / 'Dio')
    write_dio_plugin(tmp_path / 'Other', package='OtherVendor')
    assert eb_import.discover_plugins_dirs(plugin).candidates == (plugin,)
    assert [pkg.root for pkg in eb_import.survey_plugins(plugin).packages] == [plugin]
    assert not eb_import.inspect_folder(tmp_path).is_eb_tree


def test_derivative_mapping_uses_actual_component_directory(tmp_path):
    from autosar_configurator.core.davinci_importer import SipScanner, SipFile
    component = tmp_path / 'DemoComponents' / 'vBaseEnv'
    paths = []
    for chip in ('Selected', 'Wrong'):
        path = component / 'BSWMD' / 'vBRS' / chip / 'vBRS.arxml'
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text('<AUTOSAR/>')
        paths.append(SipFile(path, 'vBRS', b'<AUTOSAR/>'))
    mapping = component / 'GeneratorMsr' / 'DerivativeMapping_vBRS.xml'
    mapping.parent.mkdir()
    mapping.write_text('<Settings><Settings Name="Selected"><Settings Name="UUID"><Setting Name="SIP_Folder" Value="Selected"/></Settings></Settings></Settings>')
    selected = SipScanner(tmp_path)._filter_by_derivative_mapping('vBRS', paths, 'UUID')
    assert [p.path for p in selected] == [paths[0].path]


def test_explicit_ecuc_folder_does_not_exclude_other_config_models(tmp_path):
    from autosar_configurator.core.davinci_importer import DaVinciProject
    (tmp_path / 'Components').mkdir()
    (tmp_path / 'Values').mkdir()
    models = tmp_path / 'Config' / 'ECUC'
    models.mkdir(parents=True)
    source = models / 'Swc.arxml'
    source.write_text('<AUTOSAR/>')
    dpa = tmp_path / 'App.dpa'
    dpa.write_text('<ProjectAssistant><Folders><SIP>.</SIP><ECUC>Values</ECUC><AUTOSAR>Config/ECUC</AUTOSAR></Folders></ProjectAssistant>')
    project = DaVinciProject.from_file(dpa)
    assert [p for _relative, p in project.external_model_files()] == [source]


def test_sip_root_correction_reports_multiple_ancestor_roots(tmp_path):
    from autosar_configurator.core.davinci_importer import DaVinciProject
    (tmp_path / 'Components').mkdir()
    inner = tmp_path / 'Inner'
    (inner / 'Components').mkdir(parents=True)
    app = inner / 'App'
    app.mkdir()
    dpa = app / 'App.dpa'
    dpa.write_text('<ProjectAssistant><Folders><SIP>Missing</SIP></Folders></ProjectAssistant>')
    with pytest.raises(ValueError, match='Ambiguous corrected SIP roots'):
        DaVinciProject.from_file(dpa)


def test_processor_generic_condition_keeps_its_full_identity(tmp_path):
    import json
    from autosar_configurator.core.hardware.tresos_properties_parser import parse_chip_name
    from autosar_configurator.core.hardware.chip_identity import preview_chip_identity
    from autosar_configurator.core.hardware.chip_database import ChipDatabase
    generic = 'Generic_CortexR52_ASIMD'
    parsed = parse_chip_name(generic)
    assert parsed.name == generic and parsed.model == ''
    (tmp_path / 'module.json').write_text(json.dumps({'files': [{'path': 'Os.arxml', 'chips': [generic]}]}))
    result = preview_chip_identity(source_dirs=[tmp_path], chip_database=ChipDatabase(), name=generic)
    assert result.status == 'matched' and result.chip.name == generic


def test_resource_export_uses_shared_identity_without_plugin_prefix(tmp_path):
    from autosar_configurator.core.davinci_importer import McalResourceExtractor
    resource = tmp_path / 'GlobalHardware' / 'resource'
    resource.mkdir(parents=True)
    (resource / 'TC397_BGA100.properties').write_text('Port.ResourceCount: 4\n')
    (resource / 'CortexR52_Custom.properties').write_text('Port.ResourceCount: 2\n')
    resources = McalResourceExtractor(tmp_path).extract_all_chips_resources()
    assert resources['TC397_BGA100']['Port']['ResourceCount'] == '4'
    assert 'CortexR52_Custom' in resources  # unknown name is not guessed as Custom


@pytest.mark.parametrize('davinci', [True, False])
def test_ambiguous_source_roots_do_not_mutate_existing_project(tmp_path, davinci):
    from autosar_configurator.core.workspace_manager import WorkspaceManager
    from tests.core.test_davinci_project_import_e2e import _create_sample_sip_and_davinci
    dpa, source = _create_sample_sip_and_davinci(tmp_path)
    write_dio_plugin(source / 'Define' / 'EbPlugins' / 'eclipse' / 'SecondDio')
    manager = WorkspaceManager()
    target = tmp_path / 'target'
    project = manager.create_project('p', target / 'p.dpa', format_version=8)
    project.selected_chip = 'Keep'
    before = (project.derivative_uuid, project.derivative_name, project.selected_chip,
              list(project.module_libraries), project.eb_source_root, project.import_mode)
    before_paths = sorted(p.relative_to(target).as_posix() for p in target.rglob('*'))
    with pytest.raises(ValueError, match='Ambiguous EB plugin roots'):
        if davinci:
            manager.import_davinci_project(dpa, into_project=project, mcal_source_dir=source)
        else:
            manager.import_eb_project(source, into_project=project)
    after = (project.derivative_uuid, project.derivative_name, project.selected_chip,
             list(project.module_libraries), project.eb_source_root, project.import_mode)
    assert after == before
    assert sorted(p.relative_to(target).as_posix() for p in target.rglob('*')) == before_paths


def test_single_alternative_template_root_is_inferred(tmp_path):
    plugin = write_dio_plugin(tmp_path / 'Dio')
    (plugin / 'generate_PB').rename(plugin / 'generate_PC')
    manifest = infer_from_plugin_xml(plugin)
    assert manifest.templates == 'generate_PC'


def test_multiple_template_roots_are_diagnostic_not_merged(tmp_path, caplog):
    plugin = write_dio_plugin(tmp_path / 'Dio')
    (plugin / 'generate_LT').mkdir()
    manifest = infer_from_plugin_xml(plugin)
    assert manifest.templates is None
    assert 'generate_PB' in caplog.text and 'generate_LT' in caplog.text


def test_direct_plugin_link_mode_survives_save_and_reload(tmp_path):
    from autosar_configurator.core.workspace_manager import WorkspaceManager
    from tests.core.test_eb_import_modes import DIO_EPC
    plugin = write_dio_plugin(tmp_path / 'Dio')
    epc_dir = plugin / 'Config' / 'output'
    epc_dir.mkdir(parents=True)
    (epc_dir / 'Dio.epc').write_text(DIO_EPC, encoding='utf-8')
    manager = WorkspaceManager()
    project, loaded, failed = manager.import_eb_project(plugin, target_dir=tmp_path / 'out', mode='link')
    assert 'Dio' in loaded and not failed
    reloaded, reload_failed = WorkspaceManager().load_project(project.path)
    assert not reload_failed
    assert 'Dio' in reloaded.module_managers


def test_cli_fails_cleanly_on_missing_sip_root_without_creating_output(tmp_path, caplog):
    from autosar_configurator.core.davinci_import_cli import DaVinciImportCLI

    dpa = tmp_path / 'isolated' / 'Project.dpa'
    dpa.parent.mkdir(parents=True)
    dpa.write_text('<Project Version="1"><Folders/></Project>', encoding='utf-8')
    output_dir = tmp_path / 'out_pkg'

    rc = DaVinciImportCLI().run(['--project', str(dpa), '--output', str(output_dir)])

    assert rc == 1
    assert 'SIP root not found' in caplog.text
    assert not output_dir.exists()
