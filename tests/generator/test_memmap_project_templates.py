"""Read-only integration checks for the two THA6206 project template packs.

The native workspace and original Vector outputs are optional test data.
Generation always targets pytest's temporary directory.
"""
from copy import deepcopy
from pathlib import Path
import re

import pytest

from autosar_configurator.core import project_paths
from autosar_configurator.core.workspace_manager import WorkspaceManager
from autosar_configurator.generator import CodeGenerator
from autosar_configurator.generator.memmap_eb import render_headers

_WORKSPACE = Path(__file__).resolve().parents[3]
_CASES = [
    ("project5/StartApplication/StartApplication.dpa", "StartApplication_org2", 46, 1353),
    ("StartApplication5/StartApplication5.dpa", "StartApplication_Motor", 38, 647),
]
_EXCLUDED_HEADERS = (
    "Brs_MemMap.h", "CanTrcv_MemMap.h", "MemMap_Cfg.h", "Os_MemMap.h",
    "Resource_MemMap.h", "vBRS_MemMap.h", "vSet_MemMap.h", "VTTMemMap_MemMap.h",
)


def test_section_artifact_overrides_implementation_default(tmp_path):
    """A prefix can explicitly place one symbol in another artifact."""
    source = _WORKSPACE / "project5/StartApplication/templates/MemMap/MemMap_Implementations.m"
    if not source.exists():
        pytest.skip("External MemMap EB templates are not installed")
    system = tmp_path / "system"
    system.mkdir()
    (system / "implementation.arxml").write_text(
        """<AUTOSAR xmlns="http://autosar.org/schema/r4.0"><BSW-IMPLEMENTATION>
        <SHORT-NAME>Demo</SHORT-NAME><RESOURCE-CONSUMPTION><SHORT-NAME>Ram</SHORT-NAME>
        <MEMORY-SECTIONS>
          <MEMORY-SECTION><SHORT-NAME>CODE</SHORT-NAME></MEMORY-SECTION>
          <MEMORY-SECTION><SHORT-NAME>CONST</SHORT-NAME><PREFIX-REF>/Demo/Ram/Special</PREFIX-REF>
            <SYMBOL>CALIB</SYMBOL></MEMORY-SECTION>
        </MEMORY-SECTIONS>
        <SECTION-NAME-PREFIXS><SECTION-NAME-PREFIX><SHORT-NAME>Special</SHORT-NAME>
          <SYMBOL>Shared</SYMBOL><IMPLEMENTED-IN-REF>/Demo/Second</IMPLEMENTED-IN-REF>
        </SECTION-NAME-PREFIX></SECTION-NAME-PREFIXS></RESOURCE-CONSUMPTION>
        <REQUIRED-ARTIFACTS>
          <DEPENDENCY-ON-ARTIFACT><SHORT-NAME>First</SHORT-NAME><CATEGORY>MEMMAP</CATEGORY>
            <ARTIFACT-DESCRIPTOR><SHORT-LABEL>Main.h</SHORT-LABEL></ARTIFACT-DESCRIPTOR>
          </DEPENDENCY-ON-ARTIFACT>
          <DEPENDENCY-ON-ARTIFACT><SHORT-NAME>Second</SHORT-NAME><CATEGORY>OTHER</CATEGORY>
            <ARTIFACT-DESCRIPTOR><SHORT-LABEL>Second.h</SHORT-LABEL></ARTIFACT-DESCRIPTOR>
          </DEPENDENCY-ON-ARTIFACT>
        </REQUIRED-ARTIFACTS></BSW-IMPLEMENTATION></AUTOSAR>""", encoding="utf-8"
    )
    pack = tmp_path / "templates/MemMap"
    pack.mkdir(parents=True)
    (pack / source.name).write_bytes(source.read_bytes())
    (pack / "MemMap_Files.m").write_text(
        """[!INCLUDE "MemMap_Implementations.m"!]
[!MACRO "Section", "dest"="", "prefixName"="", "symbolName"="", "methodRef"="", "align"="", "sectionRef"="", "compatible"=""!]
[!"$dest"!]|[!"$prefixName"!]_[!"$symbolName"!]
[!ENDMACRO!]
[!LOOP "implementations/*"!]
[!CALL "ImplementationSections", "instance"="'Demo'", "component"="'false'"!]
[!ENDLOOP!]""", encoding="utf-8"
    )
    (pack / "MemMap_Render.m").write_text('[!"$Records"!]', encoding="utf-8")
    assert render_headers(pack, tmp_path, {}) == {"Main.h": "DEMO_CODE", "Second.h": "Shared_CALIB"}


def _tokens(file):
    # Preserve preprocessing boundaries and string literals, including pragma labels.
    source = file.read_text(encoding="utf-8", errors="replace")
    source = re.sub(r"/\*.*?\*/|//[^\n]*", "", source, flags=re.S)
    return [
        re.findall(r'"(?:\\.|[^"\\])*"|\w+|[^\s]', line)
        for line in source.splitlines() if line.strip()
    ]


def _walk(nodes):
    for node in nodes:
        yield node
        yield from _walk(node.sub_containers)


@pytest.fixture(scope="module", params=_CASES, ids=["project5", "motor"])
def memmap_project(request):
    project, reference, count, compat_count = request.param
    path = _WORKSPACE / project
    gendata = _WORKSPACE / reference / "StartApplication/Appl/GenData"
    if not path.is_file() or not (gendata / "MemMap_Compatibility.h").exists():
        pytest.skip("External MemMap ECUC and reference projects are not installed")
    proj, failures = WorkspaceManager().load_project(path)
    assert not failures, failures
    configs = {n: (m.module_def, m.configuration) for n, m in proj.module_managers.items()
               if m.configuration is not None and m.module_def is not None}
    return proj, configs, gendata, count, compat_count


def test_memmap_matches_every_java_header(memmap_project, tmp_path):
    project, configs, gendata, count, compat_count = memmap_project
    overlay, package = project_paths.template_sources(project, "MemMap")
    gen = CodeGenerator(
        *configs["MemMap"], project_template_dir=overlay, package_template_dir=package,
        all_configurations=configs, variant_name=project.active_variant,
        project_root=project_paths.project_root(project), ecu_resources=project.ecu_resources,
    )
    assert gen.generate_all(tmp_path), gen.last_error
    assert gen.memmap_batch_generated
    folder = tmp_path / "MemMap/include"
    assert all(not (folder / name).exists() for name in _EXCLUDED_HEADERS)
    cfg_source = tmp_path / "MemMap/src/MemMap_Cfg.c"
    assert "MemMap_Cfg.h" not in cfg_source.read_text(encoding="utf-8")
    refs = [
        path for path in gendata.glob("*MemMap*.h")
        if re.search(r"Module:\s*MemMap\b", path.read_text(encoding="utf-8", errors="replace")[:2500])
    ]
    assert len(refs) == count
    for ref in refs:
        assert _tokens(folder / ref.name) == _tokens(ref), ref.name
    compatibility = (folder / "MemMap_Compatibility.h").read_text(encoding="utf-8")
    assert len(re.findall(r"^#(?:el)?if defined \w+_START_SEC_", compatibility, re.M)) == compat_count
    assert "Dcm_START_SEC_CODE" not in compatibility
    assert "DCM_START_SEC_CALLOUT_CODE" in compatibility


def test_memmap_mapping_changes_follow_model(memmap_project):
    project, source, _, _, _ = memmap_project
    configs = dict(source)
    for name in ("MemMap", "vLinkGen"):
        configs[name] = (source[name][0], deepcopy(source[name][1]))
    section = next(n for n in _walk(configs["vLinkGen"][1].containers)
                   if n.short_name == "MSR_CONST" and n.definition_ref.endswith("/vLinkGenLinkerConstSection"))
    section.parameter_values["vLinkGenLinkerConstSectionName"].value = "TEST_CONST"
    setting = next(n for n in _walk(configs["MemMap"][1].containers)
                   if n.definition_ref.endswith("/MemMapGeneral"))
    setting.parameter_values["MemMapErrorChecks"].value = "AUTOSAR"
    # A section's explicit destination must not recreate an excluded header.
    sections = [n for n in _walk(configs["MemMap"][1].containers)
                if n.definition_ref.endswith("/MemMapAdditionalMemorySection")]
    assert len(sections) >= len(_EXCLUDED_HEADERS)
    for section, name in zip(sections, _EXCLUDED_HEADERS):
        section.parameter_values["MemMapMemorySectionFileName"].value = name
    folder = project_paths.resolve(project, "templates") / "MemMap"
    headers = render_headers(folder, project_paths.project_root(project), configs, project.active_variant)
    assert set(headers).isdisjoint(_EXCLUDED_HEADERS)
    for name in ("MemMap_Common.h", "MemMap_Compatibility.h", "CanIf_MemMap.h"):
        assert 'rodata = ".TEST_CONST"' in headers[name]
        assert "multiple memory allocation keywords" not in headers[name]
        assert "Nesting is not supported" in headers[name]
