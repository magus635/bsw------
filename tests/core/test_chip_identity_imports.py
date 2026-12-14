"""B imports select by unique evidence, preserving source files and selectors."""
import hashlib

import pytest

from autosar_configurator.core.hardware.chip_database import ChipDatabase, ChipDefinition
from autosar_configurator.core.hardware.project_chip_store import ProjectChipStore
from autosar_configurator.core.workspace_manager import WorkspaceManager
from tests.core.test_davinci_project_import_e2e import _create_sample_sip_and_davinci
from tests.core.test_eb_import_modes import DIO_EPC, write_dio_plugin


def _hashes(root):
    return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in root.rglob('*') if p.is_file()}


def _database(monkeypatch, *chips):
    db = ChipDatabase()
    for chip in chips:
        db.register_chip(chip)
    for module in ('chip_database', 'ecu_resource_resolver'):
        monkeypatch.setattr(f'autosar_configurator.core.hardware.{module}.get_default_chip_database', lambda: db)
    return db


@pytest.mark.parametrize('kind', ['uuid', 'vector', 'duplicate_uuid', 'model', 'unknown'])
def test_pure_davinci_import_unique_or_unresolved(tmp_path, monkeypatch, kind):
    source = tmp_path / 'source'
    dpa, _ = _create_sample_sip_and_davinci(source)
    a = ChipDefinition('THA6206_LFBGA292', derivative_uuid='UUID-THA6206',
                       selectors={'Os.OsStatus': 'STANDARD'},
                       ecu_resources={'Port': {'Own': 2}})
    b = ChipDefinition('THA6206_BGA999', derivative_uuid='other')
    text = dpa.read_text()
    if kind == 'vector':
        text = text.replace('UUID="UUID-THA6206"', 'UUID="unknown"').replace('Tongxin_THA6206', 'VECTOR_ALIAS')
        a.aliases = ['VECTOR_ALIAS']
    elif kind == 'duplicate_uuid':
        b.derivative_uuid = a.derivative_uuid
    elif kind == 'model':
        text = text.replace('UUID="UUID-THA6206"', 'UUID="unknown"')
    elif kind == 'unknown':
        text = text.replace('UUID="UUID-THA6206"', 'UUID="unknown"').replace('Tongxin_THA6206', 'UNKNOWN')
    dpa.write_text(text)
    if kind in ('vector', 'model', 'unknown'):
        mapping = source / 'sip' / 'Components' / 'Os' / 'GeneratorMsr' / 'DerivativeMapping_Os.xml'
        mapping.write_text(mapping.read_text().replace('UUID-THA6206', 'unknown'))
    _database(monkeypatch, a, b)
    before = _hashes(source)
    wm = WorkspaceManager()
    project, report = wm.import_davinci_project(dpa_path=dpa, target_dir=tmp_path / 'out', confirm=lambda *_: True)
    assert project.selected_chip == (a.name if kind in ('uuid', 'vector') else None)
    assert project.module_managers['Os'].configuration.containers[0].parameter_values['OsStatus'].value == 'EXTENDED'
    assert before == _hashes(source)
    assert not ProjectChipStore(tmp_path / 'out').list_names()
    if project.selected_chip is None:
        assert report.warnings and project.chip_identity_diagnostics
        assert 'Port.Own' not in project.ecu_resources
    else:
        assert project.ecu_resources['Port.Own'] == 2
    loaded, failures = wm.load_project(project.path)
    assert loaded.selected_chip == project.selected_chip
    assert loaded.module_managers['Os'].configuration.containers[0].parameter_values['OsStatus'].value == 'EXTENDED'
    if project.selected_chip is not None:
        from autosar_configurator.core.hardware.ecu_resource_diagnostics import check_selectors
        assert check_selectors(project, a)  # mismatch is diagnostic; no implicit selector rewrite


@pytest.mark.parametrize('kind', ['single_file', 'model', 'unique', 'merge_conflict'])
def test_pure_eb_does_not_use_available_first(tmp_path, monkeypatch, kind):
    root_name = 'THA6206' if kind == 'model' else ('THA6206_LFBGA292' if kind == 'unique' else 'source')
    source = tmp_path / root_name
    plugin = source / 'Define' / 'EbPlugins' / 'eclipse' / 'Dio_Test'
    write_dio_plugin(plugin)
    resource = plugin / 'resource'
    resource.mkdir()
    (resource / 'CortexR52_THA6206_LFBGA292.properties').write_text('Port.Own: 2\n')
    if kind in ('model', 'merge_conflict'):
        (resource / 'CortexR52_THA6206_BGA999.properties').write_text('Port.Other: 3\n')
    output = source / 'Config' / 'output'
    output.mkdir(parents=True)
    (output / 'Dio.epc').write_text(DIO_EPC)
    a = ChipDefinition('THA6206_LFBGA292')
    b = ChipDefinition('THA6206_BGA999')
    _database(monkeypatch, a, b)
    before = _hashes(source)
    wm = WorkspaceManager()
    into = None
    if kind == 'merge_conflict':
        into = wm.create_project('existing', tmp_path / 'existing' / 'existing.dpa', format_version=8)
        into.selected_chip = b.name
    project, loaded, failures = wm.import_eb_project(
        source, target_dir=tmp_path / 'out', into_project=into,
        chip_name=a.name if kind == 'merge_conflict' else None, mode='link')
    assert not failures and 'Dio' in loaded
    assert project.selected_chip == (b.name if kind == 'merge_conflict' else a.name if kind == 'unique' else None)
    assert before == _hashes(source)
    assert not project.chip_store.list_names()
    if kind == 'merge_conflict':
        assert any('conflict' in d.lower() for d in project.chip_identity_diagnostics)
    if kind in ('single_file', 'model'):
        assert not project.ecu_resources
        assert project.chip_identity_diagnostics


def test_pure_eb_import_uses_resolved_chip_for_epc_filtering(tmp_path, monkeypatch):
    source = tmp_path / 'THA6206_LFBGA292'
    plugin = source / 'Define' / 'EbPlugins' / 'eclipse' / 'Dio_Test'
    write_dio_plugin(plugin)
    for chip in ('THA6206_LFBGA292', 'THA6412_BGA516'):
        out = source / 'Config' / chip / 'output'
        out.mkdir(parents=True)
        (out / 'Dio.epc').write_text(DIO_EPC, encoding='utf-8')
    _database(monkeypatch, ChipDefinition('THA6206_LFBGA292'), ChipDefinition('THA6412_BGA516'))
    project, loaded, failed = WorkspaceManager().import_eb_project(
        source, target_dir=tmp_path / 'out', chip_name=None, mode='link'
    )
    assert project.selected_chip == 'THA6206_LFBGA292'
    assert 'Dio' in loaded and not failed
