"""Compile the generated dispatch table and run the supplier's MemIf.c on the host."""
from itertools import product
import os
from pathlib import Path
import shutil
import subprocess

import pytest

from .storage_eb_fixture import (
    PROJECT, REFERENCE, add_ea, container, custom_api, generate, model, set_values, workspace,
)

_COMPONENTS = Path(os.environ.get(
    "MICROSAR_COMPONENTS_DIR", "D:/Auto_ToolAndFirmware/ConfigureTool/CBD2401366_D01/Components"))
_FIXTURE = Path(__file__).resolve().parents[1] / "fixtures/memif"


@pytest.fixture(scope="module")
def host_gcc():
    gcc = Path(shutil.which("gcc") or "D:/msys64/ucrt64/bin/gcc.exe")
    if not gcc.is_file() or not (_COMPONENTS / "MemIf/Implementation/MemIf.c").is_file():
        pytest.skip("Native GCC and external MICROSAR implementation are required")
    if not (REFERENCE.parent / "Include/Compiler_Cfg.h").is_file():
        pytest.skip("THA6206 application compiler headers not installed")
    return gcc


@pytest.mark.parametrize("dual,dev,safe,version", [
    (False, True, False, False),
    *((True, *opts) for opts in product((False, True), repeat=3)),
])
def test_driver_dispatch(host_gcc, workspace, model, tmp_path, dual, dev, safe, version):
    if dual:
        custom_api(add_ea(model))
    set_values(container(model, "MemIfGeneral", "MemIf"),
               MemIfDevErrorDetect=dev, MemIfSafeBswChecks=safe, MemIfVersionInfoApi=version)
    memif = generate(workspace, model, tmp_path, "MemIf")
    fee = generate(workspace, model, tmp_path, "Fee")
    include = [
        _FIXTURE, memif / "include", fee / "include",
        *(PROJECT.parent / "gen" / name / "include" for name in ("MemMap", "Det", "Os", "Rte")),
        REFERENCE.parent / "Include",
        *(_COMPONENTS / name / "Implementation" for name in ("_Common", "MemIf", "Det", "Fee_30_FlexNor")),
    ]
    exe = tmp_path / "test_memif.exe"
    args = [
        host_gcc, "-std=c99", "-O2", "-Werror", "-Wno-unknown-pragmas", "-DTHA6_THA6206",
        *(f"-I{path}" for path in include),
        _FIXTURE / "memif_dispatch.c", memif / "src/MemIf_Cfg.c",
        _COMPONENTS / "MemIf/Implementation/MemIf.c", "-o", exe,
    ]
    env = os.environ.copy()
    env["PATH"] = str(host_gcc.parent) + os.pathsep + env.get("PATH", "")
    subprocess.run(args, cwd=tmp_path, env=env, check=True, timeout=60)
    result = subprocess.run([exe], cwd=tmp_path, env=env, check=True, text=True,
                            stdout=subprocess.PIPE, timeout=15)
    reports = (7 + int(version)) if dev else 0
    assert result.stdout.strip() == (
        f"devices={2 if dual else 1} reports={reports} calls={48 if dual else 12}"
    )
