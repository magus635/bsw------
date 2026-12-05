"""Diagnostics for degraded RTE Phase 2/3 input (add-rte-diagnostics-hardening)."""

import shutil

from autosar_configurator.generator.rte import RteModelExtractor, RteSchMGenerator, SwcSystemIndex
from tests.generator.test_rte_phase2_phase3 import _r, build_phase23_project


def _set_instance_ref(project, container_name: str, ref: str) -> None:
    rte_cfg = project.module_managers["Rte"].configuration
    cont = next(c for c in rte_cfg.containers if c.short_name == container_name)
    _r(cont, "RteSoftwareComponentInstanceRef", ref,
       dt="ECUC-FOREIGN-REFERENCE-DEF", vdest="SW-COMPONENT-PROTOTYPE")


def test_resolver_reports_method(tmp_path):
    _, proj_dir, _ = build_phase23_project(tmp_path)
    idx = SwcSystemIndex.load_directory(proj_dir / "system")
    swc, how = idx.resolve_swc_type_with_method("/COM/COMPOSITIONTYPE/MotorCtrl", "MotorCtrl")
    assert swc.short_name == "MotorCtrl" and how == "reference"
    swc, how = idx.resolve_swc_type_with_method("/X/Y/NoSuch", "MotorCtrl")
    assert swc.short_name == "MotorCtrl" and how == "name_fallback"
    swc, how = idx.resolve_swc_type_with_method("/X/Y/NoSuch", "NoSuch")
    assert swc is None and how == "none"
    # legacy API unchanged
    assert idx.resolve_swc_type_for_instance("/X/Y/NoSuch", "NoSuch") is None


def test_clean_project_has_no_swc_warnings(tmp_path):
    project, _, _ = build_phase23_project(tmp_path)
    _, report = RteModelExtractor.extract(project)
    assert report.warnings == []


def test_missing_system_dir_warns_once(tmp_path):
    project, proj_dir, _ = build_phase23_project(tmp_path)
    shutil.rmtree(proj_dir / "system")
    _, report = RteModelExtractor.extract(project)
    hits = [w for w in report.warnings if "system/" in w]
    assert len(hits) == 1


def test_name_fallback_warns_with_guessed_type(tmp_path):
    project, _, _ = build_phase23_project(tmp_path)
    _set_instance_ref(project, "MotorCtrl_EcuSwComposition", "/X/Y/MotorCtrl_swc")
    _, report = RteModelExtractor.extract(project)
    hits = [w for w in report.warnings if "猜测" in w]
    assert len(hits) == 1
    assert "MotorCtrl_swc" in hits[0] and "'MotorCtrl'" in hits[0]


def test_unresolved_instance_warns(tmp_path):
    project, _, _ = build_phase23_project(tmp_path)
    _set_instance_ref(project, "MotorCtrl_EcuSwComposition", "/X/Y/NoSuchSwc")
    _, report = RteModelExtractor.extract(project)
    hits = [w for w in report.warnings if "无法解析" in w]
    assert len(hits) == 1 and "NoSuchSwc" in hits[0]


def test_warnings_do_not_change_generated_files(tmp_path):
    project, proj_dir, _ = build_phase23_project(tmp_path)
    shutil.rmtree(proj_dir / "system")
    out1, out2 = proj_dir / "g1", proj_dir / "g2"
    RteSchMGenerator(project, include_phase2_3=True).generate(out1, flat=False)
    RteSchMGenerator(project, include_phase2_3=True).generate(out2, flat=False)
    f1 = {p.relative_to(out1): p.read_bytes() for p in out1.rglob("*") if p.is_file()}
    f2 = {p.relative_to(out2): p.read_bytes() for p in out2.rglob("*") if p.is_file()}
    assert f1 == f2 and f1


def test_diagnostics_reach_workbench_and_validation_rule(tmp_path):
    from autosar_configurator.core.rules.rte_schm_rules import RteSchmValidationRule
    from autosar_configurator.generator.rte import RteWorkbenchService

    project, _, _ = build_phase23_project(tmp_path)
    _set_instance_ref(project, "MotorCtrl_EcuSwComposition", "/X/Y/NoSuchSwc")
    codes = {d.code for d in RteWorkbenchService(project).collect_diagnostics()}
    assert "SWC_TYPE_UNRESOLVED" in codes
    cfg = project.module_managers["Rte"].configuration
    res = RteSchmValidationRule().validate(None, cfg, project)
    assert any("code=SWC_TYPE_UNRESOLVED" in (m.details or "") for m in res.messages)
