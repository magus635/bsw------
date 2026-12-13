"""B identity contract; no source arbitration or template seeding."""
import importlib
import json

import pytest
import yaml

from autosar_configurator.core.hardware.chip_database import ChipDatabase, ChipDefinition
from autosar_configurator.core.hardware.chip_exporter import ChipDefinitionExporter, chip_checksum
from autosar_configurator.core.hardware.project_chip_store import ProjectChipStore
from autosar_configurator.core.hardware.tresos_properties_parser import (
    TresosPropertiesParser, build_chip_from_properties, resource_file_matches_chip,
)
from autosar_configurator.core.workspace_manager import WorkspaceProject

BASE = {'name': 'THA6206_LFBGA292', 'family': 'THA6', 'package': 'LFBGA292', 'description': ''}
# Frozen from unchanged HEAD 1ffb78f chip_database.py/chip_exporter.py before B edits.
GOLDENS = [
    ({}, 'sha256:447b6d084a65c45c7f26dbf02618ee7b8712198a046546e18356dabc09853454'),
    ({'metadata': {'z': 1, 'vector_derivative_id': 'Vector_X', 'a': 2}},
     'sha256:64a1947dc21decea223fb27b7169669bafca10ee0c82943afe0e91f588508690'),
    ({'derivative_uuid': '12345678-ABCD'},
     'sha256:f6ec0e05abbb40c959e7f9f1c752233b083cd6efde7a91ae6ca737cf7d16202a'),
]


@pytest.mark.parametrize('extra,checksum', GOLDENS)
def test_legacy_export_golden_save_and_project_roundtrip(tmp_path, extra, checksum):
    expected = {**BASE, **extra}
    source = tmp_path / 'source.yaml'
    source.write_text(yaml.safe_dump(expected, sort_keys=False))
    chip = ChipDatabase()._load_chip_from_yaml(source)
    exporter = ChipDefinitionExporter()
    assert exporter.to_yaml_dict(chip) == expected
    assert chip_checksum(chip) == checksum
    # The designer's save operation uses this same exporter.
    saved = tmp_path / 'designer.yaml'
    exporter.save_yaml(chip, saved)
    saved_chip = ChipDatabase()._load_chip_from_yaml(saved)
    store = ProjectChipStore(tmp_path / 'project')
    store.save(saved_chip)
    loaded = store.load(chip.name)
    assert exporter.to_yaml_dict(loaded) == expected
    assert chip_checksum(loaded) == checksum
    if 'metadata' in extra:
        assert list(loaded.metadata) == ['z', 'vector_derivative_id', 'a']
        assert 'vector_derivative_id' not in exporter.to_yaml_dict(loaded)


@pytest.mark.parametrize('extra', [{'vector_derivative_id': 'VECTOR', 'aliases': ['alias']},
                                  {'vector_derivative_id': '', 'aliases': []}])
def test_optional_identity_roundtrip(tmp_path, extra):
    source = tmp_path / 'chip.yaml'
    source.write_text(yaml.safe_dump({**BASE, **extra}))
    chip = ChipDatabase()._load_chip_from_yaml(source)
    data = ChipDefinitionExporter().to_yaml_dict(chip)
    if extra['aliases']:
        assert data['aliases'] == ['alias']
        assert data['vector_derivative_id'] == 'VECTOR'
        assert chip_checksum(chip) != GOLDENS[0][1]
    else:
        assert 'aliases' not in data and 'vector_derivative_id' not in data
        assert chip_checksum(chip) == GOLDENS[0][1]
    store = ProjectChipStore(tmp_path / 'project')
    store.save(chip)
    assert ChipDefinitionExporter().to_yaml_dict(store.load(chip.name)) == data


def _api():
    return importlib.import_module('autosar_configurator.core.hardware.chip_identity')


def _candidates(*chips):
    api = _api()
    return [api.ChipCandidate(chip, source='library', path=f'/library/{chip.name}.yaml') for chip in chips]


@pytest.mark.parametrize('kind', ['uuid', 'vector', 'alias', 'model', 'conflict'])
def test_ambiguity_never_uses_name_or_first_fallback(kind):
    api = _api()
    a = ChipDefinition('THA6206_LFBGA292', derivative_uuid='A')
    b = ChipDefinition('THA6206_BGA999', derivative_uuid='B')
    clues = {}
    if kind == 'uuid':
        b.derivative_uuid = 'A'
        clues = {'derivative_uuid': 'a', 'name': a.name}
    elif kind == 'vector':
        a.metadata = b.metadata = {'vector_derivative_id': 'V'}
        clues = {'vector_derivative_id': 'v', 'name': a.name}
    elif kind == 'alias':
        a.aliases = b.aliases = ['V']
        clues = {'vector_derivative_id': 'V'}
    elif kind == 'model':
        clues = {'name': 'THA6206'}
    else:
        clues = {'derivative_uuid': 'A', 'name': b.name}
    result = api.resolve_chip_identity(_candidates(b, a), **clues)
    assert result.status == 'ambiguous' and result.chip is None
    assert {c.chip.name for c in result.candidates} == {a.name, b.name}
    assert result.diagnostics and result.evidence
    reversed_result = api.resolve_chip_identity(_candidates(a, b), **clues)
    assert [c.chip.name for c in result.candidates] == [c.chip.name for c in reversed_result.candidates]


@pytest.mark.parametrize('clues', [{'derivative_uuid': 'UUID'}, {'vector_derivative_id': 'V'},
                                  {'name': 'THA6206_LFBGA292'}, {'name': 'Tongxin_THA6206'}])
def test_unique_identity_and_project_copy_priority(clues):
    api = _api()
    library = ChipDefinition(BASE['name'], derivative_uuid='UUID', metadata={'vector_derivative_id': 'V'})
    local = ChipDefinition(BASE['name'], derivative_uuid='UUID', metadata={'vector_derivative_id': 'V'},
                           description='local')
    candidates = _candidates(library, ChipDefinition('TC397_BGA292')) + [
        api.ChipCandidate(local, source='project', path='/project/chips/c.yaml')]
    result = api.resolve_chip_identity(candidates, **clues)
    assert result.status == 'matched' and result.chip is local
    assert {c.source for c in result.candidates} == {'project', 'library'}
    assert len(result.candidates) == 3  # all snapshots retained, not just the winning match
    assert api.resolve_chip_identity(candidates, name='unknown').status == 'unmatched'
    assert api.resolve_chip_identity(candidates).status == 'unmatched'


@pytest.mark.parametrize('stem,name,family', [
    ('CotexR52_THA6206_LFBGA292', 'THA6206_LFBGA292', 'THA6'),
    ('CortexR52_THA6206_LFBGA292', 'THA6206_LFBGA292', 'THA6'),
    ('CortexR52_TC397_BGA292', 'TC397_BGA292', ''),
    ('unknown_resources', 'unknown_resources', ''),
])
def test_source_preserving_name_and_family(tmp_path, stem, name, family):
    path = tmp_path / f'{stem}.properties'
    path.write_text('Resource.NumOfCores: 2\n')
    parsed = TresosPropertiesParser().parse_file(path)
    assert parsed.chip_name == name
    chip = build_chip_from_properties(path)
    assert chip.name == name and chip.family == family
    assert not chip.derivative_uuid
    if stem == 'unknown_resources':
        assert parsed.diagnostics


@pytest.mark.parametrize('stem,chip,expected', [
    ('CotexR52_THA6206_BGA999', BASE['name'], False),
    ('CortexR52_TC397_BGA999', 'TC397_BGA292', False),
    ('Os_Resource_THA6206', BASE['name'], True),
    ('Os_Resource_THA62060x', BASE['name'], False),
    ('Os_Resource_TC397', 'TC397_BGA292', True),
])
def test_package_eligibility(stem, chip, expected):
    assert resource_file_matches_chip(stem, chip) is expected


def test_model_only_resource_cannot_hide_multiple_packages():
    api = _api()
    chips = [ChipDefinition('THA6206'), ChipDefinition('THA6206_LFBGA292'),
             ChipDefinition('THA6206_BGA999')]
    result = api.resolve_chip_identity(_candidates(*chips), name='THA6206')
    assert result.status == 'ambiguous'
    assert {c.chip.name for c in result.candidates} == {c.name for c in chips}


def test_invalid_source_yaml_is_diagnostic_without_mutation(tmp_path):
    api = _api()
    (tmp_path / 'invalid.yaml').write_text('name: [unterminated')
    project = WorkspaceProject('p', tmp_path / 'out' / 'p.dpa')
    project.chip_database = ChipDatabase()
    result = api.preview_chip_identity(project, source_dirs=[tmp_path], name='unknown')
    assert result.status == 'unmatched'
    assert any('invalid.yaml' in diagnostic for diagnostic in result.diagnostics)
    assert not project.chip_store.exists()


def test_source_preview_is_read_only_before_registration(tmp_path):
    api = _api()
    source = tmp_path / 'external'
    resource = source / 'resource'
    resource.mkdir(parents=True)
    (resource / 'CortexR52_THA6206_LFBGA292.properties').write_text('Port.Own: 1\n')
    manifest = source / 'module.json'
    manifest.write_text(json.dumps({'files': [{'path': 'missing.arxml', 'chips': [BASE['name']]}]}))
    project = WorkspaceProject('project', tmp_path / 'out' / 'project.dpa')
    project.chip_database = ChipDatabase()
    before = {p: p.read_bytes() for p in source.rglob('*') if p.is_file()}
    result = api.preview_chip_identity(project, source_dirs=[source], name=BASE['name'])
    assert result.status == 'matched' and result.chip.name == BASE['name']
    assert {c.source for c in result.candidates} == {'resource', 'manifest'}
    assert any(c.definition_path.endswith('missing.arxml') for c in result.candidates)
    assert project.selected_chip is None and not project.ecu_resources
    assert not project.module_libraries and not project.chip_store.exists()
    assert before == {p: p.read_bytes() for p in source.rglob('*') if p.is_file()}
    project.selected_chip = 'THA6412_BGA516'
    conflict = api.preview_chip_identity(project, source_dirs=[source], name=BASE['name'])
    assert conflict.status == 'ambiguous'
    assert project.selected_chip == 'THA6412_BGA516'


def test_parse_chip_name_ignores_non_r52_prefixes_and_role_suffixes():
    from autosar_configurator.core.hardware.tresos_properties_parser import parse_chip_name
    m7 = parse_chip_name('CortexM7_S32K344_BGA257')
    assert m7.name == 'S32K344_BGA257' and m7.model == 'S32K344' and m7.package == 'BGA257'
    for raw in ('AS440_THA6206_LFBGA292', 'R440_THA6206_LFBGA292', 'TS_T40D13M10I0R0_THA6206_LFBGA292'):
        parsed = parse_chip_name(raw)
        assert parsed.name == 'THA6206_LFBGA292' and parsed.model == 'THA6206' and parsed.package == 'LFBGA292'
    for raw, exp_model in (('THA6206_Os', 'THA6206'), ('THA6206_Resource', 'THA6206'), ('S32K344_Common', 'S32K344')):
        parsed = parse_chip_name(raw)
        assert parsed.name == exp_model and parsed.model == exp_model and parsed.package == ''
    assert resource_file_matches_chip('THA6206_Os', 'THA6206_LFBGA292') is True


def test_collect_chip_candidates_ignores_unrelated_sip_yaml_and_arxml(tmp_path):
    api = _api()
    (tmp_path / 'Components' / 'Foo').mkdir(parents=True)
    (tmp_path / 'Components' / 'Foo' / 'meta.yaml').write_text('name: NotAChip\n', encoding='utf-8')
    (tmp_path / 'Config' / 'AUTOSAR').mkdir(parents=True)
    (tmp_path / 'Config' / 'AUTOSAR' / 'Can_AS440.arxml').write_text('<AUTOSAR/>', encoding='utf-8')
    (tmp_path / 'Components' / 'Foo' / 'Implementation').mkdir(parents=True)
    (tmp_path / 'Components' / 'Foo' / 'Implementation' / 'v1_dummy.properties').write_text('Dummy.Key: 1\n', encoding='utf-8')
    res_file = tmp_path / 'Components' / 'Os' / 'GeneratorMsr' / 'resource' / 'THA6206_LFBGA292' / 'resources.properties'
    res_file.parent.mkdir(parents=True)
    res_file.write_text('Os.CoreCount: 2\n', encoding='utf-8')
    candidates, _diagnostics = api.collect_chip_candidates(source_dirs=[tmp_path], chip_database=ChipDatabase())
    assert [c.chip.name for c in candidates] == ['THA6206_LFBGA292']
