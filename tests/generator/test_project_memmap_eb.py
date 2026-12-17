"""Exercise MemMap file ownership and the opt-in project EB renderer."""
from types import SimpleNamespace

import pytest

from autosar_configurator.core.model.configuration_model import EcucModuleConfiguration
from autosar_configurator.core.model.definition_model import EcucModuleDef
from autosar_configurator.generator.platform_gen import (
    generate_platform_artifacts,
    render_module_memmap_h,
)


def _project(tmp_path):
    impl = SimpleNamespace(
        root=tmp_path / "modules" / "Dcm",
        read_impl_metadata=lambda: {
            "memory_sections": [{"short_name": "DCM_CODE"}, {"short_name": "DCM_CALLOUT_CODE"}]
        },
    )
    manager = SimpleNamespace(
        configuration=EcucModuleConfiguration(short_name="Dcm", definition_ref="/MICROSAR/Dcm"),
        module_def=EcucModuleDef(short_name="Dcm"),
    )
    return SimpleNamespace(
        path=tmp_path / "Example.dpa", format_version=8, module_managers={"Dcm": manager},
        packages={"Dcm": impl}, active_variant="Default",
    )


def _run(project, out, flat=False):
    return generate_platform_artifacts(
        project, out, flat=flat, include_memmap=True, include_comstack=False,
        include_vbrs=False, compiler="LlvmHighTec",
    )


@pytest.mark.parametrize("flat", [False, True])
def test_eb_memmap_uses_project_template_and_implementation_sections(tmp_path, flat):
    p = _project(tmp_path)
    target = tmp_path / "gen"
    template = tmp_path / "templates/Dcm/Dcm_MemMap.m"
    template.parent.mkdir(parents=True)
    template.write_text(
        """/* [!"$Compiler"!] */
[!LOOP "text:split($MemorySections,' ')"!][!//
#define [!"."!]_OPEN
[!ENDLOOP!][!//
""", encoding="utf-8")
    _run(p, target, flat=flat)
    actual = target / ("include/Dcm_MemMap.h" if flat else "MemMap/include/Dcm_MemMap.h")
    assert list(target.rglob("Dcm_MemMap.h")) == [actual]
    assert actual.read_text().splitlines() == [
        "/* LlvmHighTec */", "#define DCM_CODE_OPEN", "#define DCM_CALLOUT_CODE_OPEN"
    ]
    original = actual.read_bytes()
    modified = actual.stat().st_mtime_ns
    _run(p, target, flat=flat)
    assert actual.stat().st_mtime_ns == modified
    template.write_text("[!NOCODE!][!ENDNOCODE!]", encoding="utf-8")
    with pytest.raises(ValueError, match="Empty MemMap template"):
        _run(p, target, flat=flat)
    assert actual.read_bytes() == original


def test_no_eb_memmap_keeps_platform_renderer(tmp_path):
    p = _project(tmp_path)
    _run(p, tmp_path / "gen")
    dst = tmp_path / "gen/MemMap/include/Dcm_MemMap.h"
    assert dst.read_text(encoding="utf-8") == render_module_memmap_h("Dcm", compiler="LlvmHighTec")
