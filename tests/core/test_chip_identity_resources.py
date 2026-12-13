"""B deferred resources and generator qualification, independent of real source trees."""
import pytest

from autosar_configurator.core.hardware.chip_database import ChipDatabase, ChipDefinition
from autosar_configurator.core.hardware.ecu_resource_resolver import EcuResourceResolver
from autosar_configurator.core.workspace_manager import WorkspaceProject
from autosar_configurator.generator.generator import CodeGenerator


def _write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


@pytest.mark.parametrize('count', [1, 2])
def test_unselected_resources_deferred_but_public_build_remains(tmp_path, count, caplog):
    for index in range(count):
        _write(tmp_path / 'Def' / 'plugins' / 'Resource_X' / 'resource' /
               f'Os_Resource_THA{6206 + index}.properties', f'Os.Chip{index}: {index}\n')
    _write(tmp_path / 'Def' / 'plugins' / 'build.properties', 'Build.Public: YES\n')
    _write(tmp_path / 'Def' / 'plugins' / 'unknown.properties', 'Port.Unknown: 9\n')
    _write(tmp_path / 'autosar' / 'Port_THA6206_LFBGA292.arxml', '<AUTOSAR/>')
    project = WorkspaceProject('p', tmp_path / 'p.dpa')
    project.chip_database = ChipDatabase()
    project.chip_database.register_chip(ChipDefinition('THA6206_LFBGA292', ecu_resources={'Port': {'Yaml': 1}}))
    with caplog.at_level('WARNING'):
        resolved = EcuResourceResolver().resolve(project)
    assert resolved == {'Build.Public': True}
    assert project.selected_chip is None
    assert 'selected chip' in caplog.text.lower() and 'unknown.properties' in caplog.text
    templates = tmp_path / 'templates'
    templates.mkdir()
    gen = CodeGenerator.__new__(CodeGenerator)
    gen.project_template_dir = templates
    gen.selected_chip = None
    assert gen._load_ecu_resources() == resolved


def test_package_filter_applies_outside_resource_and_to_templates(tmp_path):
    _write(tmp_path / 'Def' / 'plugins' / 'Os_THA6206_BGA999.properties', 'Os.Wrong: 1\n')
    _write(tmp_path / 'templates' / 'Os' / 'Os_THA6206_BGA999.properties', 'Os.TemplateWrong: 1\n')
    _write(tmp_path / 'templates' / 'Os' / 'Os_THA6206_LFBGA292.properties', 'Os.TemplateOwn: 2\n')
    _write(tmp_path / 'Def' / 'plugins' / 'Os_Resource_THA6206.properties', 'Os.Model: 3\n')
    project = WorkspaceProject('p', tmp_path / 'p.dpa')
    project.chip_database = ChipDatabase()
    project.selected_chip = 'THA6206_LFBGA292'
    expected = {'Os.TemplateOwn': 2, 'Os.Model': 3}
    assert project.load_ecu_resources() == expected
    gen = CodeGenerator.__new__(CodeGenerator)
    gen.project_template_dir = tmp_path / 'templates'
    gen.selected_chip = project.selected_chip
    assert gen._load_ecu_resources() == expected
    project.selected_chip = 'THA6206_BGA999'
    assert project.load_ecu_resources() == {'Os.Wrong': 1, 'Os.TemplateWrong': 1, 'Os.Model': 3}


def test_declared_identity_and_package_conflict_rejected(tmp_path):
    path = tmp_path / 'Def' / 'plugins' / 'resource' / 'CortexR52_THA6206_LFBGA292.properties'
    _write(path, 'Resource.SupportProcessor: THA6206_BGA999\nPort.Wrong: 1\n')
    project = WorkspaceProject('p', tmp_path / 'p.dpa')
    project.chip_database = ChipDatabase()
    project.selected_chip = 'THA6206_LFBGA292'
    assert EcuResourceResolver().resolve(project) == {}


def test_import_selection_shared_read_only_boundary(tmp_path):
    from autosar_configurator.core.hardware.chip_identity import preview_chip_identity
    project = WorkspaceProject('p', tmp_path / 'p.dpa')
    project.chip_database = ChipDatabase()
    a = ChipDefinition('THA6206_LFBGA292', derivative_uuid='A')
    b = ChipDefinition('THA6206_BGA999', derivative_uuid='B')
    for chip in (a, b):
        project.chip_database.register_chip(chip)
    result = preview_chip_identity(project, name='THA6206')
    project.apply_import_chip_identity(result)
    assert project.selected_chip is None
    assert project.chip_identity_diagnostics
    result = preview_chip_identity(project, derivative_uuid='A')
    project.apply_import_chip_identity(result)
    assert project.selected_chip == a.name
    assert not project.chip_store.exists()
    result = preview_chip_identity(project, derivative_uuid='B')
    project.apply_import_chip_identity(result)
    assert project.selected_chip == a.name
    assert any('conflict' in d.lower() for d in project.chip_identity_diagnostics)
