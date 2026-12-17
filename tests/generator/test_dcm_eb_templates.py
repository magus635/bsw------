"""Read-only integration checks for the Dcm project templates.

Set DCM_EB_WORKSPACE to a directory containing the original and imported
StartApplication projects when they are not siblings of this repository.
Only the pytest temporary directory is used for generation.
"""
from copy import deepcopy
import os
from pathlib import Path
import re

import pytest

from autosar_configurator.core import project_paths
from autosar_configurator.core.workspace_manager import WorkspaceManager
from autosar_configurator.generator import CodeGenerator
from autosar_configurator.generator.platform_gen import _project_memmap_template


_WORK = Path(os.getenv("DCM_EB_WORKSPACE") or Path(__file__).resolve().parents[3])
_PROJECTS = [
    ("project5/StartApplication/StartApplication.dpa", "StartApplication_org2/StartApplication"),
    ("StartApplication5/StartApplication5.dpa", "StartApplication_Motor/StartApplication"),
]
_FILES = ("include/Dcm_Cfg.h", "include/Dcm_Lcfg.h", "src/Dcm_Lcfg.c",
          "include/Dcm_PBcfg.h", "src/Dcm_PBcfg.c")


@pytest.fixture(scope="module", params=_PROJECTS, ids=["project5", "motor"])
def example(request):
    dpa, reference = request.param
    path = _WORK / dpa
    gen_data = _WORK / reference / "Appl/GenData"
    if not path.is_file() or not (gen_data / "Dcm_Lcfg.h").is_file():
        pytest.skip("Dcm ECUC and reference projects are not installed")
    project, _ = WorkspaceManager().load_project(path)
    assert project.get_manager("Dcm") is not None
    return project, gen_data


def _generator(project):
    configs = {name: (mgr.module_def, mgr.configuration)
               for name, mgr in project.module_managers.items() if mgr.module_def and mgr.configuration}
    definition, cfg = configs["Dcm"]
    # Configuration changes in individual cases must not leak to other tests.
    cfg = deepcopy(cfg)
    configs["Dcm"] = (definition, cfg)
    overlay, package = project_paths.template_sources(project, "Dcm")
    return CodeGenerator(
        definition, cfg, project_template_dir=overlay, package_template_dir=package,
        variant_overrides=cfg.variant_overrides.get(project.active_variant, {}),
        variant_name=project.active_variant, project_variants=project.variants,
        all_configurations=configs, selected_chip=project.selected_chip,
        ecu_resources=project.ecu_resources, project_root=project_paths.project_root(project),
        package_dir_name=project_paths.package_dir_name(project, "Dcm"),
    )


def _code_lines(source):
    # Keep line boundaries, continuations, quoted strings and compound operators.
    lines = re.sub(r"/\*.*?\*/|//[^\n]*", "", source, flags=re.S).splitlines()
    tokens = re.compile(r'"(?:\\.|[^"\\])*"|\w+|>>=|<<=|\+\+|--|->|<<|>>|&&|\|\||##|[=!<>+\-*/%&|^]=|[^\s]')
    return [tokens.findall(line) for line in lines if line.strip()]


def _walk(containers, kind):
    for c in containers:
        if c.definition_ref.rsplit("/", 1)[-1] == kind:
            yield c
        yield from _walk(c.sub_containers, kind)


def test_dcm_eb_matches_vector_output(example, tmp_path):
    project, ref = example
    gen = _generator(project)
    templates = gen.get_template_info("Dcm")
    assert len(templates) == 5 and all(t["engine"] == "EB" for t in templates)
    assert gen.generate_all(tmp_path, force=True, variant=project.active_variant), gen.last_errors
    output = tmp_path / "Dcm"
    assert {p.relative_to(output).as_posix() for p in output.rglob("*") if p.is_file()} == set(_FILES)
    for relative in _FILES:
        actual = (output / relative).read_text(encoding="utf-8")
        expected = (ref / Path(relative).name).read_text(encoding="latin-1")
        assert "[!" not in actual
        assert _code_lines(actual) == _code_lines(expected), relative
    memory = _project_memmap_template(project, "Dcm", "LlvmHighTec")
    assert memory and _code_lines(memory) == _code_lines((ref / "Dcm_MemMap.h").read_text(encoding="latin-1"))


def test_dcm_dimensions_and_timer_rounding_follow_ecuc(example, tmp_path):
    project, _ = example
    gen = _generator(project)
    cfg = gen.configuration.containers
    next(_walk(cfg, "DcmDslBuffer")).parameter_values["DcmDslBufferSize"].value = 320
    next(_walk(cfg, "DcmGeneral")).parameter_values["DcmTaskTime"].value = 0.007
    assert gen.generate_all(tmp_path, flat=True, force=True), gen.last_errors
    header = (tmp_path / "include/Dcm_Cfg.h").read_text(encoding="utf-8")
    types = (tmp_path / "include/Dcm_Lcfg.h").read_text(encoding="utf-8")
    source = (tmp_path / "src/Dcm_Lcfg.c").read_text(encoding="utf-8")
    assert "DCM_STATE_TIME_S3 714u" in header
    assert "DCM_TASK_CYCLE_MS 7u" in header
    assert "Dcm_CfgNetBuffer_000[320]" in source
    assert "typedef uint16 Dcm_CfgNetBufferSizeMemType;" in types
    assert "{ { 7u, 714u }, RTE_MODE_DcmDiagnosticSessionControl_DEFAULT_SESSION" in source
    sizes = dict(re.findall(r"^#\s*define DCM_CFG(\w+)_SIZE (\d+)u", header, re.M))
    arrays = re.compile(r"CONST\([^\n]+\) Dcm_Cfg(\w+)\[(\d+)\]")
    assert arrays.findall(source) == arrays.findall(types)
    assert len(arrays.findall(source)) > 0
    for symbol, count in arrays.findall(source):
        assert sizes[symbol.upper()] == count, symbol


def test_duplicate_receive_handle_keeps_existing_files(example, tmp_path):
    project, _ = example
    gen = _generator(project)
    for rx in _walk(gen.configuration.containers, "DcmDslProtocolRx"):
        rx.parameter_values["DcmDslProtocolRxPduId"].value = 0
    original = tmp_path / "Dcm/include/Dcm_Cfg.h"
    original.parent.mkdir(parents=True)
    original.write_bytes(b"existing file\r\n")
    assert not gen.generate_all(tmp_path, force=True)
    assert "DcmDslProtocolRxPduId" in str(gen.last_errors)
    assert original.read_bytes() == b"existing file\r\n"
    assert [p for p in tmp_path.rglob("*") if p.is_file()] == [original]
