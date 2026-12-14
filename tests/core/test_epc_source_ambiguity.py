"""Approved change A: retain source identity before binding EB values."""
from pathlib import Path

import pytest

from autosar_configurator.core.config_manager import EpcFileScanner
from autosar_configurator.core import eb_import
from autosar_configurator.core.workspace_manager import WorkspaceManager
from tests.core.test_eb_import_modes import DIO_EPC, write_dio_plugin


def _values(path: Path, definition='/Vendor/Port', name='Port', container='C', value=1):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f'''<AUTOSAR><AR-PACKAGES><AR-PACKAGE><SHORT-NAME>Active</SHORT-NAME><ELEMENTS>
<ECUC-MODULE-CONFIGURATION-VALUES><SHORT-NAME>{name}</SHORT-NAME>
<DEFINITION-REF>{definition}</DEFINITION-REF><CONTAINERS><ECUC-CONTAINER-VALUE>
<SHORT-NAME>{container}</SHORT-NAME><DEFINITION-REF>{definition}/C</DEFINITION-REF>
<PARAMETER-VALUES><ECUC-NUMERICAL-PARAM-VALUE><DEFINITION-REF>{definition}/C/P</DEFINITION-REF><VALUE>{value}</VALUE>
</ECUC-NUMERICAL-PARAM-VALUE></PARAMETER-VALUES></ECUC-CONTAINER-VALUE></CONTAINERS>
</ECUC-MODULE-CONFIGURATION-VALUES></ELEMENTS></AR-PACKAGE></AR-PACKAGES></AUTOSAR>''')
    return path


def test_requested_chip_never_uses_other_chip_even_recursive(tmp_path):
    _values(tmp_path / 'Config' / 'Other' / 'output' / 'Port.epc')
    assert EpcFileScanner.find_epc_files(tmp_path, 'Requested') == {}
    assert EpcFileScanner.discover_value_candidates(tmp_path, 'Requested') == []


def test_selected_chip_filter_applies_to_standalone_output_root(tmp_path):
    output = tmp_path / 'Config' / 'Other' / 'output'
    _values(output / 'Port.epc')
    assert EpcFileScanner.discover_value_candidates(output, 'Requested') == []


def test_legacy_dictionary_rejects_multiple_sources(tmp_path):
    _values(tmp_path / 'Config' / 'A' / 'output' / 'Port.epc')
    _values(tmp_path / 'Config' / 'B' / 'output' / 'Port.epc')
    with pytest.raises(ValueError, match='[Aa]mbiguous'):
        EpcFileScanner.find_epc_files(tmp_path)


def test_candidates_keep_chip_and_definition_and_content_name(tmp_path):
    path = _values(tmp_path / 'Config' / 'A' / 'output' / 'bundle.epc', name='Instance')
    candidates = EpcFileScanner.discover_value_candidates(tmp_path, 'A')
    assert len(candidates) == 1
    candidate = candidates[0]
    assert (candidate.file, candidate.source_chip, candidate.short_name, candidate.definition_ref) == (
        path, 'A', 'Instance', '/Vendor/Port')


def test_same_definition_fragments_merge_instead_of_first_file(tmp_path):
    _values(tmp_path / 'Config' / 'A' / 'output' / 'one.epc', container='One')
    _values(tmp_path / 'Config' / 'A' / 'output' / 'two.epc', container='Two')
    values, errors = eb_import.resolve_value_candidates(EpcFileScanner.discover_value_candidates(tmp_path, 'A'))
    assert errors == {}
    assert [c.short_name for c in values['Port'].configuration.containers] == ['One', 'Two']
    assert len(values['Port'].files) == 2
    destination = tmp_path / 'written.arxml'
    eb_import.write_epc_values(values['Port'], destination)
    assert 'One' in destination.read_text() and 'Two' in destination.read_text()


@pytest.mark.parametrize('other_definition,other_value', [('/Else/Port', 1), ('/Vendor/Port', 2)])
def test_conflicting_fragments_report_all_sources(tmp_path, other_definition, other_value):
    first = _values(tmp_path / 'Config' / 'A' / 'output' / 'one.epc')
    second = _values(tmp_path / 'Config' / 'A' / 'output' / 'two.epc', definition=other_definition, value=other_value)
    values, errors = eb_import.resolve_value_candidates(EpcFileScanner.discover_value_candidates(tmp_path, 'A'))
    assert 'Port' not in values
    assert 'Port' in errors
    assert first.as_posix() in errors['Port'] and second.as_posix() in errors['Port']


def test_explicit_configuration_xdm_is_not_confused_with_definition(tmp_path):
    (tmp_path / 'Definition.xdm').write_text('''<datamodel xmlns:d="http://www.tresos.de/_projects/DataModel2/06/data.xsd"><d:chc name="Port" value="MODULE-DEF"/></datamodel>''')
    (tmp_path / 'Port.xdm').write_text('''<datamodel xmlns:d="http://www.tresos.de/_projects/DataModel2/06/data.xsd" xmlns:a="http://www.tresos.de/_projects/DataModel2/16/attribute.xsd"><d:chc name="Port" value="MODULE-CONFIGURATION"><d:ctr type="MODULE-CONFIGURATION"><a:a name="DEF" value="ASPath:/Vendor/Port"/></d:ctr></d:chc></datamodel>''')
    candidates = EpcFileScanner.discover_value_candidates(tmp_path)
    assert [(c.short_name, c.definition_ref) for c in candidates] == [('Port', '/Vendor/Port')]


def test_pure_eb_does_not_import_conflicting_value_sources(tmp_path):
    source = tmp_path / 'source'
    write_dio_plugin(source / 'Def' / 'plugins' / 'Dio')
    for chip in ('A', 'B'):
        output = source / 'Config' / chip / 'output'
        output.mkdir(parents=True)
        (output / 'Dio.epc').write_text(DIO_EPC)
    project, loaded, failed = WorkspaceManager().import_eb_project(source, target_dir=tmp_path / 'target')
    assert 'Dio' not in loaded
    assert any(name == 'Dio' and 'source' in error.lower() for name, error in failed)
    assert 'Dio' not in project.module_managers


def test_davinci_import_retains_cross_chip_source_ambiguity(tmp_path):
    from tests.core.test_davinci_project_import_e2e import _create_sample_sip_and_davinci
    dpa, source = _create_sample_sip_and_davinci(tmp_path)
    # This case deliberately has unresolved chip identity; B may otherwise
    # correctly resolve the library alias and filter out the other-chip source.
    dpa.write_text(dpa.read_text().replace('Tongxin_THA6206', 'UnrecognizedDevice'))
    original = source / 'Config' / 'THA6206_LFBGA292' / 'output' / 'Dio.epc'
    other = source / 'Config' / 'Other' / 'output' / 'bundle.epc'
    other.parent.mkdir(parents=True)
    other.write_bytes(original.read_bytes())
    project, report = WorkspaceManager().import_davinci_project(
        dpa_path=dpa, target_dir=tmp_path / 'target', mcal_source_dir=source)
    assert 'Dio' not in project.module_managers
    assert any(name == 'Dio' and 'Ambiguous value sources' in error for name, error in report.failed_modules)


def test_pure_eb_merged_sources_survive_save_and_reload(tmp_path):
    source = tmp_path / 'source'
    write_dio_plugin(source / 'Def' / 'plugins' / 'Dio')
    for name in ('one', 'two'):
        _values(source / 'Config' / 'A' / 'output' / f'{name}.epc',
                definition='/THA6_AS440_FuSa/Dio', name='Dio', container=name)
    original_sources = {p: p.read_bytes() for p in source.rglob('*') if p.is_file()}
    manager = WorkspaceManager()
    project, loaded, failed = manager.import_eb_project(source, target_dir=tmp_path / 'target')
    assert {p: p.read_bytes() for p in source.rglob('*') if p.is_file()} == original_sources
    assert 'Dio' in loaded, failed
    assert {c.short_name for c in project.module_managers['Dio'].configuration.containers} == {'one', 'two'}
    reloaded, failed_reload = WorkspaceManager().load_project(project.path)
    assert not failed_reload
    assert {c.short_name for c in reloaded.module_managers['Dio'].configuration.containers} == {'one', 'two'}
