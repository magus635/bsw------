"""Exercise the MemIf EB templates with the real project loader and generator."""
from copy import copy, deepcopy
from itertools import product
from pathlib import Path
import re

import pytest

from .storage_eb_fixture import (
    REFERENCE, ROOT, SERVICES, add_ea, container, custom_api, generate, generator, lines,
    model, set_values, workspace,
)

_OUTPUTS = {"include/MemIf_Cfg.h", "src/MemIf_Cfg.c"}


def _config(model):
    return (container(model, "MemIfGeneral", "MemIf"),
            container(model, "MemIfMemHwA", "MemIf"))


def _contents(workspace, model, dest):
    base = generate(workspace, model, dest, "MemIf")
    return ((base / "include/MemIf_Cfg.h").read_text(encoding="utf-8"),
            (base / "src/MemIf_Cfg.c").read_text(encoding="utf-8"))


def _files(path):
    return {f.relative_to(path).as_posix(): f.read_bytes() for f in path.rglob("*") if f.is_file()}


def test_memif_matches_vector_and_flat_output(workspace, model, tmp_path):
    if not (REFERENCE / "MemIf_Cfg.c").is_file():
        pytest.skip("Vector MemIf reference project not installed")
    gen = generator(workspace, model, "MemIf")
    templates = gen.get_template_info("MemIf")
    assert len(templates) == 2 and all(t["engine"] == "EB" for t in templates)
    dest = generate(workspace, model, tmp_path, "MemIf")
    assert set(_files(dest)) == _OUTPUTS
    for rel in _OUTPUTS:
        assert lines(dest / rel) == lines(REFERENCE / Path(rel).name), rel
    assert gen.generate_all(tmp_path / "flat", flat=True), gen.last_error
    assert _files(dest) == _files(tmp_path / "flat")


def test_motor_templates_with_active_project_inputs(workspace, model, tmp_path):
    overlay = ROOT / "StartApplication5/templates"
    if not overlay.is_dir():
        pytest.skip("External Motor workspace not installed")
    active = generate(workspace, model, tmp_path, "MemIf")
    other = generator(workspace, model, "MemIf", overlay=overlay)
    assert other.generate_all(tmp_path / "other"), other.last_error
    assert _files(active) == _files(tmp_path / "other/MemIf")


@pytest.mark.parametrize("dev,safe,version", tuple(product((False, True), repeat=3)))
def test_detection_reporting_and_version(workspace, model, tmp_path, dev, safe, version):
    general, _ = _config(model)
    set_values(general, MemIfDevErrorDetect=dev, MemIfSafeBswChecks=safe,
               MemIfVersionInfoApi=version)
    header, _ = _contents(workspace, model, tmp_path)
    for name, flag in (("DEV_ERROR_DETECT", dev or safe), ("DEV_ERROR_REPORT", dev),
                       ("VERSION_INFO_API", version)):
        assert f"MEMIF_{name} (STD_{'ON' if flag else 'OFF'})" in header
    assert ('#include "Det.h"' in header) == dev


@pytest.mark.parametrize("custom", [False, True])
def test_ordered_devices_and_api_override(workspace, model, tmp_path, custom):
    general, _ = _config(model)
    ea = add_ea(model)
    if custom:
        custom_api(ea)
    header, source = _contents(workspace, model, tmp_path)
    assert header.index("MEMIF_Ea (0u)") < header.index("MEMIF_Fee_30_FlexNor (1u)")
    assert "MEMIF_NUMBER_OF_DEVICES (2u)" in header
    ea_header = "BoardApi.h" if custom else "Ea.h"
    assert source.index(f'#include "{ea_header}"') < source.index('#include "Fee_30_FlexNor.h"')
    table = source.split("MemIf_MemHwaApis[MEMIF_NUMBER_OF_DEVICES] =", 1)[1].split("};", 1)[0]
    fields = re.findall(r"\b\w+\b", re.sub(r"/\*.*?\*/", "", table, flags=re.S))
    expected = []
    for device, prefix in (("Ea", "Board" if custom else "Ea"), ("Fee_30_FlexNor", "Fee_30_FlexNor")):
        wrapper = f"MemIf_{device}_WriteWrapper"
        assert source.count(f"{wrapper}(uint16 BlockNumber") == 2
        assert f"return {prefix}_Write(BlockNumber, DataBufferPtr);" in source
        expected.extend(wrapper if s == "Write" else f"{prefix}_{s}" for s in SERVICES)
    assert fields == expected
    set_values(general, MemIfNumberOfDevices=2)
    model["MemIf"][1].containers.reverse()
    assert _contents(workspace, model, tmp_path / "reversed") == (header, source)


def test_maximum_devices_have_numeric_order(workspace, model, tmp_path):
    for index in reversed(range(1, 16)):
        add_ea(model, index=index)
    header, source = _contents(workspace, model, tmp_path)
    assert "MEMIF_NUMBER_OF_DEVICES (16u)" in header
    assert re.findall(r"MEMIF_Ea_31_Adapter(\d+) \((\d+)u\)", header) == [
        (str(i), str(i)) for i in range(1, 16)]
    assert re.findall(r"\bEa_31_Adapter(\d+)_Read,", source) == [str(i) for i in range(1, 16)]
    assert source.count("_WriteWrapper(uint16") == 32


def test_ea_without_fee(workspace, model, tmp_path):
    _, fee = _config(model)
    add_ea(model)
    model["MemIf"][1].containers.remove(fee)
    del model["Fee"]
    header, source = _contents(workspace, model, tmp_path)
    assert "MEMIF_Ea (0u)" in header and "MEMIF_NUMBER_OF_DEVICES (1u)" in header
    assert '#include "Ea.h"' in source and "return Ea_Write(" in source
    assert "Fee" not in header + source


def test_derivative_and_platform_overrides(workspace, model, tmp_path):
    definition, configuration = model["vBaseEnv"]
    model["vBaseEnv"] = definition, deepcopy(configuration)
    general = container(model, "vBaseEnvGeneral", "vBaseEnv")
    target = general.reference_values["vBaseEnvTestedDerivativeRef"]
    target.value_ref = "/ActiveEcuC/vBaseEnv/vBaseEnvGeneral/Tongxin_THA6412"
    target.target = None
    header, _ = _contents(workspace, model, tmp_path)
    assert "#define MEMIF_PROCESSOR_TONGXIN_THA6412" in header
    override = copy(workspace)
    override.ecu_resources = {"MemIf.Processor": "MEMIF_PROCESSOR_TEST",
                              "MemIf.Compiler": "MEMIF_COMP_TEST"}
    header, _ = _contents(override, model, tmp_path / "resources")
    assert "#define MEMIF_PROCESSOR_TEST" in header
    assert "#define MEMIF_COMP_TEST" in header
    assert "MEMIF_PROCESSOR_TONGXIN_THA6412" not in header


@pytest.mark.parametrize("kind,statement,width", [
    ("None", "", 8), ("VoidCast", " (void)(v)", 16),
    ("SelfAssignment", " (v)=(v)", 32), ("UserDefined", " USER_DUMMY_STATEMENT(v)", 64),
])
def test_platform_sources(workspace, model, tmp_path, kind, statement, width):
    for name in ("EcuC", "vSet"):
        definition, configuration = model[name]
        model[name] = definition, deepcopy(configuration)
    set_values(container(model, "EcucGeneral", "EcuC"), AtomicVariableAccess=f"Atomic{width}BitAccess",
               AtomicBitAccessInBitfield=True, BitOrder="MSB_to_LSB", DummyStatementKind="VoidCast")
    set_values(container(model, "vSetGeneral", "vSet"), vSetDummyStatementKind=kind)
    set_values(container(model, "vSetPlatform", "vSet"), vSetBitOrder="LSB_to_MSB")
    header, _ = _contents(workspace, model, tmp_path)
    assert f"#define MEMIF_DUMMY_STATEMENT(v){statement}" in header.splitlines()
    assert f"MEMIF_USE_DUMMY_STATEMENT STD_{'OFF' if kind == 'None' else 'ON'}" in header
    assert "MEMIF_CPUTYPE_BITORDER_LSB2MSB" in header
    assert "MEMIF_ATOMIC_BIT_ACCESS_IN_BITFIELD STD_ON" in header
    assert f"MEMIF_ATOMIC_VARIABLE_ACCESS {width}u" in header
    if kind == "None":
        assert "#define MEMIF_DUMMY_STATEMENT_CONST(v)" in header.splitlines()
        del model["vSet"]
        fallback, _ = _contents(workspace, model, tmp_path / "ecuc")
        assert "MEMIF_CPUTYPE_BITORDER_MSB2LSB" in fallback
        assert "#define MEMIF_DUMMY_STATEMENT(v) (void)(v)" in fallback
        del model["EcuC"]
        minimal, _ = _contents(workspace, model, tmp_path / "minimal")
        assert "# define MEMIF_DUMMY_STATEMENT(v) (void)(v)" in minimal
        assert "MEMIF_DUMMY_STATEMENT_CONST" not in minimal
        assert "MEMIF_ATOMIC_VARIABLE_ACCESS" not in minimal


def _reject(workspace, model, dest, reason):
    previous = dest / "MemIf/include/MemIf_Cfg.h"
    previous.parent.mkdir(parents=True)
    previous.write_bytes(b"unchanged")
    gen = generator(workspace, model, "MemIf")
    assert not gen.generate_all(dest)
    assert reason in gen.last_error
    assert _files(dest) == {"MemIf/include/MemIf_Cfg.h": b"unchanged"}


@pytest.mark.parametrize("field", ("IncludeFile", *SERVICES))
def test_explicit_api_must_be_complete(workspace, model, tmp_path, field):
    _, device = _config(model)
    api = custom_api(device)
    del api.parameter_values[f"MemIfMemHwA{field}"]
    _reject(workspace, model, tmp_path, "Incomplete MemIfMemHwAAPI")


@pytest.mark.parametrize("scenario,reason", [
    ("count", "MemIfNumberOfDevices"), ("empty", "between 1 and 16"),
    ("too-many", "between 1 and 16"), ("duplicate-id", "contiguous"),
    ("gap", "contiguous"), ("missing-id", "contiguous"),
    ("non-numeric", "contiguous"), ("fraction", "contiguous"),
    ("unresolved", "Unresolved MemIfMemHwARef"), ("wrong-target", "FeeGeneral or EaGeneral"),
    ("missing-reference", "Unresolved MemIfMemHwARef"), ("symbol-collision", "Duplicate MemIf API name"),
    ("duplicate-target", "Duplicate MemIf target"), ("missing-device", "Missing MemIf device"),
    ("empty-service", "Incomplete MemIfMemHwAAPI"), ("two-apis", "At most one MemIfMemHwAAPI"),
    ("missing-general", "MemIfGeneral"),
])
def test_invalid_device_configuration_preserves_outputs(workspace, model, tmp_path, scenario, reason):
    general, fee = _config(model)
    cfg = model["MemIf"][1]
    if scenario == "count":
        set_values(general, MemIfNumberOfDevices=2)
    elif scenario == "empty":
        cfg.containers.remove(fee)
    elif scenario == "too-many":
        for idx in range(1, 17):
            dev = deepcopy(fee)
            dev.short_name = f"Extra{idx}"
            set_values(dev, MemIfMemHwAId=idx)
            cfg.add_container(dev)
    elif scenario == "duplicate-id":
        set_values(add_ea(model), MemIfMemHwAId=1)
    elif scenario == "missing-id":
        del fee.parameter_values["MemIfMemHwAId"]
    elif scenario in ("gap", "non-numeric", "fraction"):
        set_values(fee, MemIfMemHwAId={"gap": 3, "non-numeric": "bad", "fraction": 0.5}[scenario])
    elif scenario == "missing-reference":
        del fee.reference_values["MemIfMemHwARef"]
    elif scenario == "symbol-collision":
        add_ea(model, index=1)
        add_ea(model, index=2)
        model["Ea2"][1].definition_ref = model["Ea1"][1].definition_ref
    elif scenario in ("unresolved", "wrong-target", "duplicate-target"):
        device = add_ea(model) if scenario == "duplicate-target" else fee
        reference = device.reference_values["MemIfMemHwARef"]
        target = {"unresolved": "Absent", "wrong-target": "FeeStartApplication_NvmBlock1",
                  "duplicate-target": "FeeGeneral"}[scenario]
        reference.value_ref = f"/ActiveEcuC/Fee/{target}"
        reference.target = None
    elif scenario == "missing-device":
        add_ea(model, mapped=False)
    elif scenario == "empty-service":
        set_values(custom_api(fee), MemIfMemHwACancel=" ")
    elif scenario == "two-apis":
        custom_api(fee)
        custom_api(fee, "Another")
    elif scenario == "missing-general":
        cfg.containers.remove(general)
    _reject(workspace, model, tmp_path, reason)
